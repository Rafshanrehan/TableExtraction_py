import pandas as pd
import camelot
#reading csv file from website
df_premier25 = pd.read_csv("https://football-data.co.uk/mmz4281/2526/E0.csv")

df_premier25.rename(columns={'FTHG':'home_goals',
                             'FTAG':'away_goals'}, inplace=True)

pd.set_option('display.max_columns', None)   # show all columns
pd.set_option('display.width', 200)          # adjust console width
pd.set_option('display.max_colwidth', None)  # don't truncate long strings

#print(df_premier25)

#Gives us the number of tables in our pdf
table = camelot.read_pdf("foo.pdf",pages='1')
print(table)

#extract the table from pdf
table.export('foo.csv',f='csv',compress=True)
table[0].to_csv('foo.csv')
