---
title: "Tính liên thông: khối, phân tích tai và định lý Menger"
source: content/D3-graph-theory/01-graph-connectivity/index.md
source_hash: "8c3c8ff8"
translator: agent
reviewed_by: ""
---

Mạng đường của @fig:kcon-opening nối mười thị trấn, và nó liên thông. Nhưng nó không an toàn. Nếu thị trấn $d$ bị đóng, các thị trấn $a$, $b$ và $c$ mất liên lạc với phần còn lại của mạng, và việc đóng một con đường $fh$ cắt rời $h$, $i$ và $j$. Chương này hỏi một đồ thị liên thông tốt đến mức nào: phải đóng bao nhiêu thị trấn hay bao nhiêu con đường thì mạng mới rời ra, và có bao nhiêu tuyến đường giữa hai thị trấn không chung thị trấn nào.

::: figure fig:kcon-opening {fig=d3-kcon-opening width=1.0}
Một mạng gồm mười thị trấn. Các thị trấn rỗng $d$, $f$ và $h$ là đỉnh cắt: bỏ đi một trong số chúng làm mạng mất liên thông. Con đường $fh$ là một cầu. Các màu cho thấy bốn khối, những phần mà việc đóng một thị trấn không cắt rời được.
:::

Định lý Menger nối hai câu hỏi đó: số đỉnh ít nhất tách hai đỉnh bằng số đường đi lớn nhất giữa chúng không chung đỉnh trong nào.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính độ liên thông và độ liên thông cạnh của các đồ thị nhỏ, và chứng minh rằng $\kappa(G) \le \kappa'(G) \le \delta(G)$;
- tìm các đỉnh cắt và các khối của một đồ thị bằng tay và bằng một lần tìm kiếm theo chiều sâu, và vẽ cây khối - đỉnh cắt của nó;
- chứng minh một đồ thị là 2-liên thông bằng một phân tích tai hoặc bằng các chu trình qua từng cặp đỉnh;
- co các cạnh, và tìm một cạnh của một đồ thị 3-liên thông mà việc co nó giữ đồ thị 3-liên thông;
- chứng minh định lý Menger và dùng nó ở các dạng cục bộ, toàn cục, cạnh và quạt;
- tìm một tập lớn nhất các đường đi rời nhau trong một đồ thị có hướng bằng các đường tăng, và dùng nó để tính $\kappa(G)$ và $\kappa'(G)$;
- chứng minh rằng một đồ thị có bậc trung bình ít nhất $4k$ có một đồ thị con $(k + 1)$-liên thông.

## Kiến thức cần có

Từ D1 bạn cần [[walk|hành trình]], [[graph-path|đường đi]] và [[graph-cycle|chu trình]], [[connected-graph|đồ thị liên thông]] và [[connected-component|thành phần liên thông]], cùng [[bridge|cầu]] với [[depth-first-search|tìm kiếm theo chiều sâu]] (Chương 10). Bạn cũng cần [[tree|cây]] và [[leaf|lá]] (Chương 11) và các [[augmenting-path|đường tăng]] của bài toán cặp ghép hai phía (Chương 12). Các đồ thị $K_n$, $K_{m,n}$, $C_n$, $P_n$, khối lập phương $Q_d$ và [[petersen-graph|đồ thị Petersen]] là các đồ thị của Chương 9. Các chương trình dùng kiểu đồ thị của D1 (@alg:graph-type).
