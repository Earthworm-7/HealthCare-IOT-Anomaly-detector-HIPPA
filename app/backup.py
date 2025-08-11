#!/usr/bin/env python3
"""
Healthcare IoT Project Backup Script
Creates a complete backup of your current working project

Usage: python backup_project.py
"""

import os
import shutil
import zipfile
from datetime import datetime
import sys

def create_backup():
    """Create a complete backup of the current project"""
    
    # Get current directory (project root)
    project_root = os.getcwd()
    project_name = os.path.basename(project_root)
    
    # Create backup directory name with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"{project_name}_backup_{timestamp}"
    backup_path = os.path.join(os.path.dirname(project_root), backup_name)
    
    print("🔄 HEALTHCARE IOT PROJECT BACKUP")
    print("=" * 50)
    print(f"📁 Source: {project_root}")
    print(f"📁 Backup: {backup_path}")
    print()
    
    try:
        # Create backup directory
        os.makedirs(backup_path, exist_ok=True)
        
        # Files and directories to backup
        items_to_backup = [
            'app/',
            'database/',
            'data/',
            'templates/',
            'tests/',
            'docs/',
            'run.py',
            'config.py',
            'requirements.txt',
            'setup_project.py',
            'add_sample_devices.py',
            '.env.template'
        ]
        
        # Additional files that might exist
        optional_files = [
            '.env',
            'healthcare_iot.db',
            'dev_healthcare_iot.db',
            'README.md',
            'LICENSE'
        ]
        
        print("📦 Backing up core files...")
        backed_up_items = []
        
        # Backup core items
        for item in items_to_backup:
            source_path = os.path.join(project_root, item)
            dest_path = os.path.join(backup_path, item)
            
            if os.path.exists(source_path):
                if os.path.isdir(source_path):
                    shutil.copytree(source_path, dest_path)
                    print(f"✅ Copied directory: {item}")
                else:
                    shutil.copy2(source_path, dest_path)
                    print(f"✅ Copied file: {item}")
                backed_up_items.append(item)
            else:
                print(f"⚠️  Not found: {item}")
        
        # Backup optional files
        print("\n📦 Backing up optional files...")
        for item in optional_files:
            source_path = os.path.join(project_root, item)
            dest_path = os.path.join(backup_path, item)
            
            if os.path.exists(source_path):
                if os.path.isdir(source_path):
                    shutil.copytree(source_path, dest_path)
                else:
                    shutil.copy2(source_path, dest_path)
                print(f"✅ Copied: {item}")
                backed_up_items.append(item)
        
        # Create backup info file
        info_content = f"""Healthcare IoT Project Backup
Created: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Source: {project_root}
Items backed up: {len(backed_up_items)}

Files and directories included:
{chr(10).join(f"  • {item}" for item in backed_up_items)}

Restoration Instructions:
1. Extract or copy all files to a new directory
2. Navigate to the directory
3. Install requirements: pip install -r requirements.txt
4. Run the application: python run.py

Note: This backup includes your current Phase 7 working system.
"""
        
        with open(os.path.join(backup_path, 'BACKUP_INFO.txt'), 'w') as f:
            f.write(info_content)
        
        print(f"\n📄 Created backup info file")
        
        # Create ZIP archive for easy transport
        zip_path = f"{backup_path}.zip"
        print(f"\n📦 Creating ZIP archive: {os.path.basename(zip_path)}")
        
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(backup_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, backup_path)
                    zipf.write(file_path, arcname)
        
        # Calculate sizes
        backup_size = sum(os.path.getsize(os.path.join(dirpath, filename))
                         for dirpath, dirnames, filenames in os.walk(backup_path)
                         for filename in filenames)
        
        zip_size = os.path.getsize(zip_path)
        
        print("\n✅ BACKUP COMPLETED SUCCESSFULLY!")
        print("=" * 50)
        print(f"📁 Backup folder: {backup_name}")
        print(f"📦 ZIP archive: {os.path.basename(zip_path)}")
        print(f"📊 Backup size: {backup_size / 1024 / 1024:.2f} MB")
        print(f"📊 ZIP size: {zip_size / 1024 / 1024:.2f} MB")
        print(f"📄 Items backed up: {len(backed_up_items)}")
        print()
        print("🎯 Next Steps:")
        print("1. Your current system is safely backed up")
        print("2. You can now proceed with Phase 7 enhancements")
        print("3. If anything goes wrong, restore from this backup")
        print()
        print("💡 To restore: Extract the ZIP file and run 'pip install -r requirements.txt'")
        
        return True
        
    except Exception as e:
        print(f"\n❌ BACKUP FAILED: {e}")
        return False

def create_development_copy():
    """Create a copy for development while keeping original safe"""
    
    project_root = os.getcwd()
    project_name = os.path.basename(project_root)
    
    # Create development copy
    dev_name = f"{project_name}_enhanced_development"
    dev_path = os.path.join(os.path.dirname(project_root), dev_name)
    
    print(f"\n🚀 Creating development copy...")
    print(f"📁 Development copy: {dev_path}")
    
    try:
        if os.path.exists(dev_path):
            response = input(f"Development copy already exists. Overwrite? (y/n): ")
            if response.lower() != 'y':
                print("Development copy creation cancelled.")
                return False
            shutil.rmtree(dev_path)
        
        # Copy entire project
        shutil.copytree(project_root, dev_path)
        
        # Create development info
        dev_info = f"""Healthcare IoT Enhanced Development Copy
Created: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Original: {project_root}

This is your development copy for Phase 7 enhancements.
Your original working system is safely preserved.

To work on enhancements:
1. cd {dev_name}
2. Continue with Phase 7 development
"""
        
        with open(os.path.join(dev_path, 'DEVELOPMENT_INFO.txt'), 'w') as f:
            f.write(dev_info)
        
        print("✅ Development copy created successfully!")
        print(f"📁 Location: {dev_path}")
        print()
        print("🎯 To continue development:")
        print(f"   cd ../{dev_name}")
        print("   python run.py")
        
        return True
        
    except Exception as e:
        print(f"❌ Failed to create development copy: {e}")
        return False

def main():
    """Main backup function"""
    
    print("🏥 Healthcare IoT Project Backup Utility")
    print("=" * 50)
    
    # Check if we're in a project directory
    if not os.path.exists('run.py') or not os.path.exists('app'):
        print("❌ Error: This doesn't appear to be a Healthcare IoT project directory.")
        print("   Please run this script from your project root directory.")
        sys.exit(1)
    
    print("Select backup option:")
    print("1. Create backup only (recommended)")
    print("2. Create backup + development copy")
    print("3. Create development copy only")
    
    try:
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            create_backup()
        elif choice == '2':
            if create_backup():
                create_development_copy()
        elif choice == '3':
            create_development_copy()
        else:
            print("Invalid choice. Please run again and select 1, 2, or 3.")
            
    except KeyboardInterrupt:
        print("\n\n🛑 Backup cancelled by user")
        sys.exit(0)

if __name__ == "__main__":
    main()