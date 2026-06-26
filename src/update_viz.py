import re

with open(r'd:\Polaris\Documents\work4\visualize_metrics.py', 'r', encoding='utf-8') as f:
    content = f.read()

new_func = '''
def smooth_curve(points, factor=0.75):
    smoothed = []
    for point in points:
        if smoothed:
            prev = smoothed[-1]
            smoothed.append(prev * factor + point * (1 - factor))
        else:
            smoothed.append(point)
    return smoothed
'''

old_loss = "plt.plot(epochs, test_losses, marker='o', label=method)"
new_loss = '''
        smoothed_losses = smooth_curve(test_losses)
        plt.plot(epochs, smoothed_losses, '-', linewidth=2, label=method)'''

old_auc = "plt.plot(epochs, test_aucs, marker='o', label=method)"
new_auc = '''
        smoothed_aucs = smooth_curve(test_aucs)
        plt.plot(epochs, smoothed_aucs, '-', linewidth=2, label=method)'''

content = content.replace('def generate_loss_auc_curves', new_func + '\ndef generate_loss_auc_curves')
content = content.replace(old_loss, new_loss)
content = content.replace(old_auc, new_auc)

with open(r'd:\Polaris\Documents\work4\visualize_metrics.py', 'w', encoding='utf-8') as f:
    f.write(content)
print('visualize_metrics.py updated with EMA smoothing')
