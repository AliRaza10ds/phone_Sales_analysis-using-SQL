from sqlalchemy import create_engine
import os 

engine= create_engine('sqlite:///phonesales.db')


for file in os.listdir('data'):
    if '.xlsx' in file:
        df=pd.read_excel('data/'+file)
        print(df.shape)
        ingest(df,file[:-5] ,engine)

def ingest(df,table_name,engine):
    df.to_sql(table_name,con=engine,if_exists='replace',index= False)
    