from PIL import Image, ImageDraw, ImageFont
import pandas as pd
import os

try:
    # Load the Excel file
    data = pd.read_excel("list1.xlsx")
except Exception as e:
    print(f"Failed to read Excel file: {e}")
    raise e

print("=" * 60)
print("🎉 FAREWELL INVITATION CARD GENERATOR")
print("=" * 60)

# Print column names to verify
print(f"\n📊 Data loaded: {len(data)} entries")
print("Columns in data:", data.columns)

# Check if 'Name' column exists
if 'Name' in data.columns:
    name_list = data['Name'].tolist()
    max_no = len(name_list)
    
    print(f"\n👥 Found {max_no} names to process")

    # Check if template image exists
    template_path = "Card_Design.png"
    if not os.path.exists(template_path):
        print(f"\n❌ ERROR: Template image '{template_path}' not found!")
        print("Please make sure 'Card_Design.png' is in the same folder.")
        exit()
    
    print(f"✅ Template found: {template_path}")
    
    # Try to load Brittancy font
    print(f"\n🔍 Loading Brittancy font...")
    
    # Common paths where Brittancy font might be
    font_paths = [
        # Try different filename variations
        "Brittancy.ttf",
        "BRITTANCY.ttf",
        "brittancy.ttf",
        "Brittany.ttf",
        "BRITTANY.ttf",
        # Try OTF format
        "Brittancy.otf",
        "BRITTANCY.otf",
        # Windows Fonts directory
        "C:\\Windows\\Fonts\\Brittancy.ttf",
        "C:\\Windows\\Fonts\\BRITTANCY.ttf",
        "C:\\Windows\\Fonts\\Brittany.ttf",
        # User directories
        os.path.expanduser("~\\Desktop\\Brittancy.ttf"),
        os.path.expanduser("~\\Downloads\\Brittancy.ttf"),
        os.path.expanduser("~\\Fonts\\Brittancy.ttf"),
    ]
    
    font = None
    selected_font_path = None
    
    for path in font_paths:
        if os.path.exists(path):
            try:
                # Try size 80-100 for the name (adjust as needed)
                font = ImageFont.truetype(path, 90)
                selected_font_path = path
                print(f"✅ Font loaded: {os.path.basename(path)}")
                break
            except Exception as e:
                print(f"⚠️  Could not load {path}: {str(e)[:50]}")
                continue
    
    if font is None:
        print("\n⚠️  Brittancy font not found. Please:")
        print("1. Download Brittancy font from: https://www.dafont.com/brittancy.font")
        print("2. Save it in the same folder as this script")
        print("3. Rename it to 'Brittancy.ttf'")
        print("\nUsing Arial as fallback for now...")
        
        # Fallback to Arial
        fallback_fonts = [
            "arial.ttf",
            "C:\\Windows\\Fonts\\arial.ttf",
            "C:\\Windows\\Fonts\\calibri.ttf",
            "C:\\Windows\\Fonts\\times.ttf",
        ]
        
        for fallback in fallback_fonts:
            if os.path.exists(fallback):
                try:
                    font = ImageFont.truetype(fallback, 90)
                    print(f"✅ Using fallback font: {os.path.basename(fallback)}")
                    break
                except:
                    continue
        
        if font is None:
            print("⚠️  Using default font")
            font = ImageFont.load_default()
            font = font.font_variant(size=90)

    print(f"\n🎨 Creating invitation cards...")
    print("-" * 60)
    
    # Create output directory if it doesn't exist
    output_dir = "Generated_Invitations"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"📁 Created output directory: {output_dir}")
    
    # Iterate through each name
    successful = 0
    failed = 0
    
    for idx, name in enumerate(name_list):
        try:
            # Clean the name
            clean_name = str(name).strip().title()
            
            # Open the invitation template image
            im = Image.open(template_path)
            d = ImageDraw.Draw(im)

            # Define text properties
            # Golden color - adjust if needed based on your card design
            text_color = (255, 215, 0)  # Golden RGB
            
            # POSITION FOR THE NAME
            # Based on your card design, the name should go at a specific position
            # You might need to adjust these coordinates
            
            # Option 1: Centered position (for "Raju Bahadar" position in your example)
            # The exact coordinates depend on your image resolution
            image_width, image_height = im.size
            center_x = image_width // 2
            
            # Try these Y positions (adjust based on testing):
            # y_position = 900   # Higher up
            # y_position = 950   # Middle
            y_position = 1000    # Lower down (where "Raju Bahadar" appears in your example)
            
            # Get text dimensions
            if hasattr(d, 'textbbox'):  # Modern PIL
                bbox = d.textbbox((0, 0), clean_name, font=font)
                text_width = bbox[2] - bbox[0]
                text_height = bbox[3] - bbox[1]
            else:  # Legacy PIL
                text_width, text_height = d.textsize(clean_name, font=font)
            
            # Calculate centered position
            x_position = center_x - (text_width // 2)
            
            # Alternative: Manual positioning if centered doesn't work
            # x_position = 500  # Adjust this value
            # y_position = 980  # Adjust this value
            
            # Add the name to the image
            d.text((x_position, y_position), clean_name, font=font, fill=text_color)
            
            # Save the invitation
            # Clean filename
            safe_name = "".join(c for c in clean_name if c.isalnum() or c in (' ', '-', '_')).rstrip()
            safe_name = safe_name.replace(' ', '_')
            
            output_path = os.path.join(output_dir, f"Invitation_{safe_name}.png")
            im.save(output_path)
            
            successful += 1
            print(f"✅ ({idx+1}/{max_no}) Created: {clean_name}")
            
            # Create a test preview for first 3 names
            if idx < 3:
                preview_path = os.path.join(output_dir, f"PREVIEW_{safe_name}.png")
                im.save(preview_path)
                print(f"   📋 Preview saved: {preview_path}")
            
        except Exception as e:
            failed += 1
            print(f"❌ ({idx+1}/{max_no}) Failed for {name}: {str(e)[:50]}")
            continue
    
    print("-" * 60)
    print(f"\n📊 RESULTS:")
    print(f"✅ Successfully created: {successful}")
    print(f"❌ Failed: {failed}")
    
    if successful > 0:
        print(f"\n📁 All invitations saved in: {output_dir}/")
        print(f"\n💡 TIP: Check the PREVIEW_*.png files to verify positioning.")
        print("   If names are not aligned correctly, adjust the coordinates:")
        print("   - x_position: Horizontal position (increase to move right)")
        print("   - y_position: Vertical position (increase to move down)")
        print("   - font size: In line with 'font = ImageFont.truetype(..., 90)'")
    
    print("=" * 60)
    print("🎉 Process completed!")

else:
    print("\n❌ ERROR: 'Name' column not found in Excel file.")
    print(f"Available columns: {list(data.columns)}")