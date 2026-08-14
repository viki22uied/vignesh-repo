# Renders real cell source + real output from notebooks/02_your_first_readable_model.ipynb
# (cells 18-20, already executed by the user) as clean code-panel images.
# These are real numbers from a real prior run, not generated data.
import matplotlib.pyplot as plt

def render_panel(path, title, code_lines, output_lines):
    fig, ax = plt.subplots(figsize=(7.5, 3.2))
    ax.axis('off')
    fig.patch.set_facecolor('#FAFAFA')
    ax.set_facecolor('#FAFAFA')

    y = 0.92
    ax.text(0.02, y, title, transform=ax.transAxes, fontsize=11, color='#1B2A4A',
             fontweight='bold', family='monospace')
    y -= 0.16
    for line in code_lines:
        ax.text(0.02, y, line, transform=ax.transAxes, fontsize=9.5, color='#111111',
                 family='monospace')
        y -= 0.13
    y -= 0.06
    ax.axhline(y + 0.05, color='#CCCCCC', linewidth=0.8, xmin=0.02, xmax=0.98)
    for line in output_lines:
        ax.text(0.02, y, line, transform=ax.transAxes, fontsize=9.5, color='#2E7D6B',
                 family='monospace', fontweight='bold')
        y -= 0.13

    plt.tight_layout()
    plt.savefig(path, dpi=200, facecolor='#FAFAFA')
    plt.close()

# Image 1: in-sample, depth=4 tree (notebooks/02_your_first_readable_model.ipynb, cell 20)
render_panel(
    'case2_insample.png',
    'In: Precision@K, depth=4 tree, in-sample',
    [
        'tree_score_d4 = tree.predict_proba(X)[:, 1]',
        'for k in (20, 50):',
        '    precision_at_k(tree_score_d4, y, k)',
    ],
    [
        'Precision@20: tree(depth=4) 0.600',
        'Precision@50: tree(depth=4) 0.680',
    ],
)

# Image 2: client holdout, depth=4 tree (notebooks/02_your_first_readable_model.ipynb, cell 18)
render_panel(
    'case2_holdout.png',
    'In: Precision@K, depth=4 tree, client holdout',
    [
        'tree_d4_holdout.fit(X_train, y_train)',
        'test_scores_d4 = tree_d4_holdout.predict_proba(X_test)[:, 1]',
        'for k in (20, 50):',
        '    precision_at_k(test_scores_d4, y_test, k)',
    ],
    [
        'Holdout Precision@20: tree(depth=4) 0.600',
        'Holdout Precision@50: tree(depth=4) 0.520',
    ],
)

print('wrote case2_insample.png, case2_holdout.png')
