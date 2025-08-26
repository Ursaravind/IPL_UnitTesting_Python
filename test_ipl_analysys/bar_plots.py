import matplotlib.pyplot as plt

def plot(x_bar,y_bar,title,x_label,y_label,path=""):
    plt.figure(figsize=(10, 6))
    plt.bar(x_bar, y_bar, color='skyblue')
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.title(title,fontweight = "bold")
    
    plt.xticks(rotation=45,ha="right")
    plt.savefig(path)
    plt.tight_layout()
    plt.show()