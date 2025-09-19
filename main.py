import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Generate synthetic data
np.random.seed(42)
dates = pd.to_datetime(['2023-01-01', '2023-02-01', '2023-03-01', '2023-04-01', '2023-05-01',
                       '2023-06-01', '2023-07-01', '2023-08-01', '2023-09-01', '2023-10-01'])
platforms = ['Netflix', 'Disney+', 'Hulu', 'Amazon Prime Video']
data = []
for date in dates:
    for platform in platforms:
        sentiment_score = np.random.normal(loc=0.5, scale=0.2)  # Mean sentiment around 0.5
        if platform == 'Netflix':
            sentiment_score += np.sin(date.month / 6 * np.pi) * 0.1 # Add some seasonality
        if platform == 'Disney+':
            sentiment_score += np.cos(date.month / 6 * np.pi) * 0.05 # Add some seasonality
        sentiment_score = max(0, min(1, sentiment_score)) # Ensure score is between 0 and 1
        data.append({'Date': date, 'Platform': platform, 'Sentiment Score': sentiment_score})

df = pd.DataFrame(data)

# Create the plot
plt.figure(figsize=(12, 6))
sns.lineplot(x='Date', y='Sentiment Score', hue='Platform', data=df)
plt.title('Sentiment Trends for Streaming Platforms Over Time')
plt.xlabel('Date')
plt.ylabel('Sentiment Score')
plt.legend(title='Platform')
plt.grid(True)
plt.tight_layout()
plt.show()