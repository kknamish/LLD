"""
Problem statement
Design a Database Connection Management System supporting:
1. PostgreSQL
2. MySQL
3. MongoDB
The application should create the appropriate database connection based on the database type requested by the client.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass

@dataclass
class ConnectionResponse:
    status: bool
    source: str
    message: str

class DbConnection(ABC):

    @abstractmethod
    def connect(self) -> ConnectionResponse:
        ...

    @abstractmethod
    def disconnect(self) -> ConnectionResponse:
        ...

class PostgreSQLConnection(DbConnection):

    def connect(self) -> ConnectionResponse:
        return ConnectionResponse(
            status=True,
            source='pgsql',
            message='Connected to PostgreSQL successfully.'
        )

    def disconnect(self) -> ConnectionResponse:
        return ConnectionResponse(
            status=True,
            source='pgsql',
            message='Disconnected to PostgreSQL successfully.'
        )
    
class MySQLConnection(DbConnection):

    def connect(self) -> ConnectionResponse:
        return ConnectionResponse(
            status=True,
            source='mysql',
            message='Connected to MySQL successfully.'
        )
    
    def disconnect(self) -> ConnectionResponse:
        return ConnectionResponse(
            status=True,
            source='mysql',
            message='Disconnected to MySQL successfully.'
        )
    
class MongoDBConnection(DbConnection):

    def connect(self) -> ConnectionResponse:
        return ConnectionResponse(
            status=True,
            source='mongo',
            message='Connected to MongoDB successfully.'
        )

    def disconnect(self) -> ConnectionResponse:
        return ConnectionResponse(
            status=True,
            source='mongo',
            message='Disconnected to MongoDB successfully.'
        )

class DbConnectionFactory:
    def __init__(self):
        self._registry = {}

    def register(self, connection_type: str, connection: type[DbConnection]):
        if connection_type in self._registry:
            raise ValueError(f'Connection: {connection_type} already registered')

        if not issubclass(connection, DbConnection):
            raise ValueError(f'Connection is not of required type')

        self._registry[connection_type] = connection

    def create(self, connection_type: str):
        connection = self._registry.get(connection_type)

        if connection is None:
            raise ValueError(f'Connection type: {connection_type} is not supported')

        return connection()

class DbConnectionService:
    def __init__(self, factory):
        self._factory = factory
        self._connections = {}

    def connect(self, connection_type):
        if connection_type in self._connections:
            raise ValueError(f'A connection to {connection_type} already exists.')

        connection = self._factory.create(connection_type)
        response = connection.connect()

        if response.status:
            self._connections[connection_type] = connection

        return response

    def disconnect(self, connection_type):
        connection = self._connections.get(connection_type)

        if connection is None:
            raise ValueError(f'No connection exists for {connection_type}')

        response = connection.disconnect()

        if response.status:
            del self._connections[connection_type]

        return response

factory = DbConnectionFactory()
factory.register('pgsql', PostgreSQLConnection)
factory.register('mysql', MySQLConnection)
factory.register('mongo', MongoDBConnection)

db = DbConnectionService(factory)

connection = db.connect('pgsql')
print(connection)
connection = db.disconnect('pgsql')
print(connection)