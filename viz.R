# R visualization
library(ggplot2)
df <- read.csv('data/synthetic/disease_progression.csv')
ggplot(df, aes(x=Age, y=Glucose, color=factor(Outcome))) + geom_point(alpha=.6) + theme_minimal()