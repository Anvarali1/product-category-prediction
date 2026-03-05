from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier

def train_models(df):

    X = df[['price','brand','event_type','session_views']]
    y = df['category']

    X_train,X_test,y_train,y_test = train_test_split(
        X,y,test_size=0.2,random_state=42
    )

    dt = DecisionTreeClassifier()
    rf = RandomForestClassifier()
    knn = KNeighborsClassifier()

    dt.fit(X_train,y_train)
    rf.fit(X_train,y_train)
    knn.fit(X_train,y_train)

    return dt, rf, knn, X_test, y_test