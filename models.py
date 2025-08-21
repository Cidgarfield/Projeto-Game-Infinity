from peewee import *
from conexao import *

class BaseModel(Model):
    
    class Meta:
        database = db
        
    
class Registro(BaseModel):
    
    id_usuario = AutoField(primary_key=True)
    nome = CharField(unique=True)
    email = CharField()
    nascimento = DateField()
    _senha = CharField()
        
    def set_senha(self):
        return self._senha
    
class Personagem(BaseModel):
    
    id_usuario_fk = ForeignKeyField(Registro, backref='personagens')
    nomePersonagem = CharField()
    cor_pele = IntegerField()
    cor_cabelo = IntegerField()
    classe = CharField()
    raça = CharField()
    
class Atributo(BaseModel):
    
    id_personagem_fk = ForeignKeyField(Personagem, backref='atributos')    
    forca = IntegerField()
    inteligencia = IntegerField()
    agilidade = IntegerField()
    defesa = IntegerField()
    vida = IntegerField()


                    