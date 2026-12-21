from typing import Any, Dict, List, Optional, Tuple
from pymongo import MongoClient
from pymongo.errors import PyMongoError

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """
     
    def __init__(self, username: str, password: str, host: str, port: int, db: str, col: str) -> None:
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections.
        # 
        # Initialize Connection 
        #
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (username,password,host,port)) 
        self.database = self.client['%s' % (db)] 
        self.collection = self.database['%s' % (col)] 
    
    @staticmethod
    def _require_dict(value: Any, name: str) -> None:
        """Raises TypeError if value is not a dict."""
        if not isinstance(value, dict):
            raise TypeError(f"{name} must be a dict, got {type(value).__name__}")

    @staticmethod
    def _require_count(value: Any, name: str) -> None:
        """Raises TypeError/ValueError unless value is an int that is 0 or more."""
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"{name} must be an int, got {type(value).__name__}")
        if value < 0:
            raise ValueError(f"{name} cannot be negative")

    # Method to return the next available record number for use in the create method
    def get_next_record_number(self) -> int:
        """Returns the next available record number for auto-incrementing"""
        last_record = self.collection.find_one(sort=[("rec_num", -1)])
        if last_record:
            return last_record["rec_num"] + 1
        else:
            return 1
            
    # Method to implement the C in CRUD. 
    def create(self, data: Dict[str, Any]) -> bool:
        """Inserts a document into the animals collection (C in CRUD)
        
        data - dict of field/value pairs for the new animal
        
        Returns True if MongoDB acknowledged the insert
        Raises TypeError if data is not a dict or ValueError if it is empty.
        """
        self._require_dict(data, "data")
        if not data:
            raise ValueError("Nothing to save, because data parameter is empty") 
        
        document = dict(data)
        document["rec_num"] = self.get_next_record_number()
        try:
            result = self.collection.insert_one(document)
            return result.acknowledged
        except PyMongoError as e:
            print(f"Error inserting document: {e}")
            return False
        
    # Method to implement the R in CRUD.
    def read(self,
        query: Dict[str, Any],
        projection: Optional[Dict[str, int]] = None,
        sort: Optional[List[Tuple[str, int]]] = None,
        limit: int = 0,
        skip: int = 0) -> List[Dict[str, Any]]:
        """Queries documents from the animals collection using find() (R in CRUD).

        query      - filter dict, e.g. {"breed": "Labrador Retriever Mix"}.
                        MongoDB operators work too, e.g. {"age_upon_outcome_in_weeks": {"$gt": 20}}.
                        An empty dict matches every document.
        projection - optional fields to include/exclude, e.g. {"name": 1, "breed": 1, "_id": 0}
        sort       - optional list of (field, direction) pairs; 1 = ascending, -1 = descending,
                        e.g. [("age_upon_outcome_in_weeks", -1)]
        limit      - optional max number of documents to return (0 means no limit)
        skip       - optional number of matching documents to skip (useful for paging)

        Returns a list of matching documents (empty list if there are none or on error).
        """
        self._require_dict(query, "query")
        if projection is not None:
            self._require_dict(projection, "projection")
        if sort is not None and not isinstance(sort, list):
            raise TypeError(f"sort must be a list of (field, direction) tuples, got {type(sort).__name__}")
        self._require_count(limit, "limit")
        self._require_count(skip, "skip")
        
        try:
            cursor = self.collection.find(query, projection)
            if sort:
                cursor = cursor.sort(sort)
            if skip:
                cursor = cursor.skip(skip)
            if limit:
                cursor = cursor.limit(limit)
            return list(cursor)
        except PyMongoError as e:
            print(f"Error querying documents: {e}")
            return []

    # Method to implement the U in CRUD
    def update(self, query: Dict[str, Any], new_values: Dict[str, Any], many: bool = True) -> int:
        """Finds document(s) matching query and changes them (U in CRUD).

        query      - non-empty filter dict, same format as read()
        new_values - non-empty dict of changes. If no MongoDB update operator
                        (like $set or $inc) is used, the values are wrapped in $set.
        many       - True uses update_many(), False uses update_one()

        Returns the number of documents modified.
        """
        self._require_dict(query, "query")
        self._require_dict(new_values, "new_values")
        if not query:
            raise ValueError("No query provided")
        if not new_values:
            raise ValueError("No update data provided")
        if not isinstance(many, bool):
            raise TypeError("many must be True or False")

        # update calls require an operator such as $set, so add it if missing
        if not any(key.startswith("$") for key in new_values):
            new_values = {"$set": new_values}

        try:
            if many:
                result = self.collection.update_many(query, new_values)
            else:
                result = self.collection.update_one(query, new_values)
            return result.modified_count
        except PyMongoError as e:
            print(f"Error updating documents: {e}")
            return 0

    # Method to implement the D in CRUD
    def delete(self, query: Dict[str, Any], delete_many: bool = True) -> int:
        """Finds document(s) matching query and removes them (D in CRUD).

        query - non-empty filter dict, same format as read()
        delete_many  - True uses delete_many(), False uses delete_one()

        Returns the number of documents removed.
        """
        self._require_dict(query, "query")
        # An empty query matches every document, so refuse it to prevent
        # accidentally wiping the whole collection
        if not query:
            raise ValueError("No query provided")
        if not isinstance(delete_many, bool):
            raise TypeError("delete_many must be True or False")

        try:
            if delete_many:
                result = self.collection.delete_many(query)
            else:
                result = self.collection.delete_one(query)
            return result.deleted_count
        except PyMongoError as e:
            print(f"Error deleting documents: {e}")
            return 0
        
