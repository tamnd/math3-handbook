---
title: Nhân tử và định lý Petersen
source: content/D3-graph-theory/03-factors/index.md
source_hash: "29186275"
translator: agent
reviewed_by: ""
---

Sáu đội thi đấu một giải. Mỗi đội đấu với mỗi đội khác một lần, và mỗi đội đấu một trận trong mỗi vòng. Họ cần bao nhiêu vòng, và ta lên lịch các vòng như thế nào? Mỗi vòng là một cặp ghép hoàn hảo của $K_6$, và năm vòng của @fig:fctr-opening dùng mỗi cạnh đúng một lần. Một lịch như vậy chia các cạnh của một đồ thị thành các đồ thị con bao trùm cùng một loại.

::: figure fig:fctr-opening {fig=d3-fctr-opening width=0.5}
Một lịch thi đấu vòng tròn cho sáu đội. Mỗi màu là một vòng, một cặp ghép hoàn hảo của $K_6$. Vòng $i$ lấy cạnh từ tâm $5$ tới $i$ và các cạnh $\{i - j, i + j\}$ modulo 5 với $j = 1, 2$.
:::

Chương này nghiên cứu các đồ thị con bao trùm đó, các nhân tử. Một 1-nhân tử là một cặp ghép hoàn hảo, và một 2-nhân tử là một tập các chu trình rời nhau đi qua mọi đỉnh. Năm 1891 Petersen chứng minh rằng một đồ thị bậc ba không có cầu có một 1-nhân tử và mọi đồ thị chính quy bậc chẵn có một 2-nhân tử. Ta chứng minh cả hai, ở dạng mạnh hơn, rồi chứng minh định lý Sumner về các đồ thị không chứa vuốt. Cuối chương, khối ghép của Tutte biến việc tìm một đồ thị con có các bậc cho trước thành việc tìm một cặp ghép hoàn hảo.

## Mục tiêu

Học xong chương này, bạn có thể:

- chia $K_{2n}$ và một đồ thị hai phía chính quy thành các cặp ghép hoàn hảo;
- chỉ ra rằng một đồ thị chính quy có đủ độ liên thông cạnh có một cặp ghép hoàn hảo đi qua hoặc tránh các cạnh cho trước;
- tìm một 2-nhân tử của một đồ thị chính quy bậc chẵn từ một chu trình Euler, và chia $K_{2k+1}$ thành các chu trình Hamilton;
- dùng vuốt để chỉ ra rằng một đồ thị có cặp ghép hoàn hảo;
- biến một câu hỏi về một $f$-nhân tử thành một câu hỏi về một cặp ghép hoàn hảo, và giải nó bằng thuật toán bông hoa.

## Kiến thức cần có

Từ D1 bạn cần [[regular-graph|đồ thị chính quy]], [[eulerian-circuit|chu trình Euler]] (@thm:euler-trail), định lý Hall và @cor:match-regular, định lý Petersen (@thm:match-petersen) và lịch thi đấu vòng tròn của @prop:col-round-robin. Từ Chương 1 bạn cần [[k-edge-connected-graph|độ liên thông cạnh]]. Từ Chương 2 bạn cần định lý Tutte (@thm:gmat-tutte) và thuật toán bông hoa (@alg:gmat-blossom).
