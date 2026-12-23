---
title: Tóm tắt
source: content/D3-graph-theory/03-factors/summary.md
source_hash: "99276d98"
translator: agent
reviewed_by: ""
---

- Một nhân tử là một đồ thị con bao trùm. Một $k$-nhân tử là $k$-chính quy: một 1-nhân tử là một cặp ghép hoàn hảo, và một 2-nhân tử là một tập các chu trình rời nhau đi qua mọi đỉnh. Một phân tích nhân tử chia tập cạnh thành các nhân tử.
- $K_{2n}$ và mọi đồ thị hai phía chính quy đều phân tích được thành 1-nhân tử. Một đồ thị bậc ba có cầu thì không, vì cầu nằm trong mọi cặp ghép hoàn hảo.
- Một đồ thị $r$-chính quy, $(r - 1)$-liên thông cạnh, có số đỉnh chẵn vẫn giữ được một cặp ghép hoàn hảo sau khi bỏ đi $r - 1$ cạnh bất kỳ. Vậy trong một đồ thị bậc ba không có cầu, mọi cạnh đều nằm trong một cặp ghép hoàn hảo.
- Mọi đồ thị $2k$-chính quy đều phân tích được thành 2-nhân tử, nhờ một chu trình Euler và một cặp ghép hoàn hảo trong một đồ thị hai phía $k$-chính quy. Các đường zíc zắc của Walecki chia $K_{2k+1}$ thành các chu trình Hamilton.
- Mọi đồ thị liên thông không chứa vuốt có số đỉnh chẵn đều có một cặp ghép hoàn hảo. Các đồ thị đường không chứa vuốt.
- Khối ghép của Tutte biến một $f$-nhân tử của $G$ thành một cặp ghép hoàn hảo của một đồ thị lớn hơn $G_f$. Vậy thuật toán bông hoa tìm được các $f$-nhân tử, và định lý Tutte cho định lý $f$-nhân tử cùng điều kiện của Erdős và Gallai về dãy bậc.
