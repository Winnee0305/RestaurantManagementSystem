# Charming Thyme Trattoria Management System

A comprehensive restaurant management system built in Python that handles reservations and menu management for the Charming Thyme Trattoria.

## Program Output

![Page 1](assets/page1.png)

![Page 2](assets/page2.png)

![Page 3](assets/page3.png)

![Page 4](assets/page4.png)

## 📋 Project Overview

This system provides a complete solution for managing restaurant operations including:

- **Reservation Management**: Add, update, cancel, and display reservations
- **Menu Management**: Browse menu items and get random recommendations
- **Data Persistence**: All data is stored in text files for easy management

## 🚀 Features

### Reservation Management

- **Add Reservations**: Create new reservations with customer details
- **Update Reservations**: Modify existing reservation information
- **Cancel Reservations**: Remove reservations from the system
- **Display Reservations**: View all current reservations
- **Capacity Management**: Automatic checking of available time slots
- **Date Validation**: Ensures reservations are made for future dates only

### Menu Management

- **Complete Menu Display**: View all menu items (dishes, drinks, desserts)
- **Category Filtering**: Browse specific categories (dishes, drinks, desserts)
- **Random Recommendations**: Get random suggestions for each category
- **Price Information**: All items include pricing in Malaysian Ringgit (RM)

## 📁 Project Structure

```
RestaurantManagementSystem/
├── python.py          # Main application file
├── reservation.txt    # Reservation data storage
├── menuItems.txt      # Menu items data storage
└── README.md                   # This documentation file
```

## 🛠️ Technical Details

### Dependencies

- **Python 3.x** (No external libraries required)
- Built-in modules used:
  - `datetime` - For date and time handling
  - `os` - For system operations
  - `random` - For random menu recommendations

### Data Storage Format

- **Reservations**: `DATE|TIME_SLOT|NAME|EMAIL|PHONE|NUMBER_OF_PEOPLE`
- **Menu Items**: `CATEGORY|ITEM_NAME|PRICE`

### Time Slots

The system supports 4 time slots:

- Slot 1: Early evening
- Slot 2: Dinner time
- Slot 3: Late evening
- Slot 4: Night service

## 🎯 Usage

### Running the Application

```bash
python python_23027964.py
```

### Main Menu Options

1. **Reservations Page** - Access all reservation management features
2. **Menu Page** - Browse menu and get recommendations
3. **Exit** - Quit the application

### Reservation Management

1. **Add Reservation**

   - Enter reservation date (future dates only)
   - Select time slot
   - Provide customer details (name, email, phone)
   - Specify number of people
   - System checks capacity availability

2. **Update Reservation**

   - Search by customer information
   - Modify any reservation details
   - Save changes to file

3. **Cancel Reservation**

   - Search by customer information
   - Remove reservation from system

4. **Display Reservations**
   - View all current reservations
   - See reservation details in formatted table

### Menu Management

1. **View Complete Menu** - Display all menu items
2. **Dessert Menu Only** - Show only dessert items
3. **Dish Menu Only** - Show only main dishes
4. **Drinks Menu Only** - Show only beverages
5. **Random Dessert Recommendation** - Get random dessert suggestion
6. **Random Dish Recommendation** - Get random main dish suggestion
7. **Random Drinks Recommendation** - Get random beverage suggestion

## 📊 Sample Data

### Menu Categories

- **DISH**: Main courses (Beef Wellington, Lobster Thermidor, etc.)
- **DRINKS**: Beverages (Wine, Cocktails, Mocktails, etc.)
- **DESSERT**: Sweet treats (Crème Brûlée, Chocolate Lava Cake, etc.)

### Reservation Data

The system includes sample reservations with customer information, dates, time slots, and party sizes.

## 🔧 Development Information

- **Created**: June 24, 2023
- **Developers**: Chew Win Nee, Jayne Kwang ZinXuen, Lai Jia Hao, Lee Jing Ying
- **Language**: Python 3.x
- **File Format**: Text-based data storage

## 📝 Features in Detail

### Input Validation

- Email format validation
- Phone number validation
- Date format and future date checking
- Capacity checking for time slots
- Menu option validation

### User Interface

- Clean, formatted console interface
- Clear navigation options
- Error handling with user-friendly messages
- Consistent formatting with borders and separators

### Data Management

- File-based data persistence
- CRUD operations for reservations
- Automatic data validation
- Backup and recovery through text files

## 🚨 Error Handling

The system includes comprehensive error handling for:

- File not found errors
- Invalid input formats
- Date validation errors
- Capacity overflow prevention
- Menu option validation

**Charming Thyme Trattoria Management System** - A complete restaurant management solution built with Python.
