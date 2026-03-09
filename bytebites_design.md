classDiagram
    class Customer {
        +name: String
        +purchaseHistory: List~Transaction~
    }
    class Item {
        +name: String
        +price: double
        +category: String
        +popularityRating: int
    }
    class ItemCatalog {
        +items: List~Item~
        +filterByCategory(category: String): List~Item~
    }
    class Transaction {
        +selectedItems: List~Item~
        +totalCost: double
        +computeTotalCost(): double
    }
    Customer ||--o{ Transaction : has
    Transaction ||--o{ Item : contains
    ItemCatalog ||--o{ Item : manages
    Customer --> ItemCatalog : browses