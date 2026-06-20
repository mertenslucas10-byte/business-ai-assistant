#!/usr/bin/env python3
"""
Digital Clock - Display current time in multiple time zones
Real-time updating clock with timezone support
"""

import time
import os
from datetime import datetime
import pytz
from typing import List, Dict

class DigitalClock:
    """Displays current time in multiple time zones"""
    
    def __init__(self, timezones: List[str] = None):
        """Initialize clock with timezones"""
        if timezones is None:
            timezones = [
                'UTC',
                'Europe/Amsterdam',
                'America/New_York',
                'Asia/Tokyo',
                'Australia/Sydney'
            ]
        
        self.timezones = timezones
        self.running = True
    
    def get_time_in_timezone(self, tz_name: str) -> Dict[str, str]:
        """Get formatted time for a specific timezone"""
        try:
            tz = pytz.timezone(tz_name)
            now = datetime.now(tz)
            
            return {
                'timezone': tz_name,
                'time': now.strftime('%H:%M:%S'),
                'date': now.strftime('%A, %B %d, %Y'),
                'utc_offset': now.strftime('%z')
            }
        except Exception as e:
            return {'error': str(e)}
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def display_clock(self):
        """Display clock with all timezones"""
        try:
            while self.running:
                self.clear_screen()
                
                # Header
                print("\n" + "="*80)
                print("⏰ GLOBAL DIGITAL CLOCK - MULTIPLE TIME ZONES")
                print("="*80 + "\n")
                
                # Display each timezone
                for i, tz in enumerate(self.timezones, 1):
                    time_data = self.get_time_in_timezone(tz)
                    
                    if 'error' not in time_data:
                        # Get emoji for timezone
                        emoji = self.get_timezone_emoji(tz)
                        
                        print(f"{emoji} {i}. {time_data['timezone']:<25}", end="")
                        print(f"│ {time_data['time']:<12}", end="")
                        print(f"│ UTC {time_data['utc_offset']}")
                        print(f"     {time_data['date']}")
                        print()
                
                # Footer
                print("="*80)
                print(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                print("Press Ctrl+C to exit")
                print("="*80 + "\n")
                
                # Update every second
                time.sleep(1)
        
        except KeyboardInterrupt:
            print("\n✅ Clock stopped. Goodbye!")
            self.running = False
    
    def get_timezone_emoji(self, tz_name: str) -> str:
        """Get emoji for timezone"""
        emoji_map = {
            'UTC': '🌍',
            'Europe/Amsterdam': '🇳🇱',
            'Europe/London': '🇬🇧',
            'Europe/Paris': '🇫🇷',
            'Europe/Berlin': '🇩🇪',
            'America/New_York': '🇺🇸',
            'America/Los_Angeles': '🇺🇸',
            'America/Chicago': '🇺🇸',
            'America/Denver': '🇺🇸',
            'Asia/Tokyo': '🇯🇵',
            'Asia/Shanghai': '🇨🇳',
            'Asia/Hong_Kong': '🇭🇰',
            'Asia/Singapore': '🇸🇬',
            'Asia/Bangkok': '🇹🇭',
            'Asia/Dubai': '🇦🇪',
            'Asia/Kolkata': '🇮🇳',
            'Australia/Sydney': '🇦🇺',
            'Australia/Melbourne': '🇦🇺',
            'Pacific/Auckland': '🇳🇿',
            'Africa/Johannesburg': '🇿🇦',
            'America/Toronto': '🇨🇦',
            'America/Mexico_City': '🇲🇽',
            'America/Sao_Paulo': '🇧🇷'
        }
        return emoji_map.get(tz_name, '🕐')
    
    def add_timezone(self, tz_name: str):
        """Add a new timezone"""
        try:
            pytz.timezone(tz_name)
            if tz_name not in self.timezones:
                self.timezones.append(tz_name)
                print(f"✅ Timezone {tz_name} added!")
            else:
                print(f"⚠️ Timezone {tz_name} already exists")
        except pytz.exceptions.UnknownTimeZoneError:
            print(f"❌ Unknown timezone: {tz_name}")
    
    def remove_timezone(self, tz_name: str):
        """Remove a timezone"""
        if tz_name in self.timezones:
            self.timezones.remove(tz_name)
            print(f"✅ Timezone {tz_name} removed!")
        else:
            print(f"⚠️ Timezone {tz_name} not found")
    
    def list_available_timezones(self):
        """List all available timezones"""
        print("\n📍 AVAILABLE TIMEZONES:\n")
        for i, tz in enumerate(sorted(pytz.all_timezones), 1):
            print(f"{i:4}. {tz}")
            if i % 5 == 0:
                input("Press Enter to continue...")
    
    def show_menu(self):
        """Show interactive menu"""
        while True:
            print("\n🕐 DIGITAL CLOCK MENU")
            print("-" * 40)
            print("1. Start Clock (Real-time display)")
            print("2. Add Timezone")
            print("3. Remove Timezone")
            print("4. View Current Timezones")
            print("5. List Available Timezones")
            print("6. Set Custom Timezones")
            print("7. Get Time in Single Timezone")
            print("8. Exit")
            print("-" * 40)
            
            choice = input("Select option (1-8): ").strip()
            
            if choice == "1":
                self.display_clock()
            
            elif choice == "2":
                tz = input("Enter timezone name (e.g., Asia/Tokyo): ").strip()
                self.add_timezone(tz)
            
            elif choice == "3":
                tz = input("Enter timezone name to remove: ").strip()
                self.remove_timezone(tz)
            
            elif choice == "4":
                print("\n📍 CURRENT TIMEZONES:")
                for i, tz in enumerate(self.timezones, 1):
                    emoji = self.get_timezone_emoji(tz)
                    print(f"   {i}. {emoji} {tz}")
            
            elif choice == "5":
                self.list_available_timezones()
            
            elif choice == "6":
                print("\nEnter timezone names (comma-separated):")
                print("Example: UTC,Europe/Amsterdam,America/New_York,Asia/Tokyo")
                tz_input = input("Timezones: ").strip()
                self.timezones = [tz.strip() for tz in tz_input.split(',')]
                print(f"✅ Set {len(self.timezones)} timezones")
            
            elif choice == "7":
                tz = input("Enter timezone name: ").strip()
                data = self.get_time_in_timezone(tz)
                if 'error' not in data:
                    print(f"\n⏰ {data['timezone']}")
                    print(f"   Time: {data['time']}")
                    print(f"   Date: {data['date']}")
                    print(f"   UTC Offset: {data['utc_offset']}\n")
                else:
                    print(f"❌ {data['error']}\n")
            
            elif choice == "8":
                print("✅ Goodbye!")
                break
            
            else:
                print("❌ Invalid choice. Try again.")


class AnalogClock:
    """ASCII art analog clock"""
    
    @staticmethod
    def display_analog():
        """Display ASCII analog clock"""
        while True:
            now = datetime.now()
            hours = now.hour % 12
            minutes = now.minute
            seconds = now.second
            
            os.system('clear' if os.name == 'posix' else 'cls')
            
            print("\n" + "="*50)
            print("🕐 ANALOG CLOCK (ASCII)")
            print("="*50 + "\n")
            
            # Simple circular representation
            size = 15
            clock = [[' ' for _ in range(size*2)] for _ in range(size)]
            
            # Draw circle
            import math
            center_x, center_y = size - 1, size - 1
            
            for angle in range(0, 360, 6):
                rad = math.radians(angle)
                x = int(center_x + (size-2) * math.cos(rad))
                y = int(center_y + (size-2) * math.sin(rad))
                if 0 <= x < size*2 and 0 <= y < size:
                    clock[y][x] = '●'
            
            # Draw center dot
            clock[center_y][center_x] = '◉'
            
            # Print clock
            for row in clock:
                print(''.join(row))
            
            print("\n" + "="*50)
            print(f"⏰ {now.strftime('%H:%M:%S')}")
            print("="*50)
            
            time.sleep(1)


def main():
    """Main entry point"""
    print("\n🕐 WELCOME TO DIGITAL CLOCK WITH TIMEZONES\n")
    
    choice = input("Select mode:\n1. Digital Clock (Timezones)\n2. Analog Clock\nChoice (1-2): ").strip()
    
    if choice == "1":
        clock = DigitalClock()
        clock.show_menu()
    elif choice == "2":
        try:
            AnalogClock.display_analog()
        except KeyboardInterrupt:
            print("\n✅ Clock stopped!")
    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()
