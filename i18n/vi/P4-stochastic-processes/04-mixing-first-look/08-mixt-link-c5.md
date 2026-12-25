---
title: "Liên hệ: phân cụm phổ trong C5"
source: content/P4-stochastic-processes/04-mixing-first-look/08-mixt-link-c5.md
source_hash: "4d4faed1"
translator: agent
reviewed_by: ""
---

Mục này so sánh độ dẫn của một xích với độ dẫn của các tập đỉnh trong C5. Không có phần nào phía sau phụ thuộc vào nó.

## Cắt một đồ thị làm hai {#sec:mixt-clustering-link link=C5}

Chương 9 của C5 tìm các nhóm trong dữ liệu. Nó nối các điểm giống nhau bằng các cạnh có trọng số $w_{ij} \ge 0$ và cắt đồ thị ở chỗ có ít cạnh đi ngang qua. Với một tập đỉnh $S$, nó định nghĩa [[conductance|độ dẫn]] (@def:spc-conductance)
$$ \varphi(S) = \frac{w(S, \bar S)}{\min(\operatorname{vol} S, \operatorname{vol} \bar S)} , \qquad \varphi(G) = \min_S \varphi(S) , $$
trong đó $\operatorname{vol} S$ là tổng các bậc $d_i = \sum_j w_{ij}$ trong $S$. Giả sử đồ thị liên thông và có ít nhất hai đỉnh. Bước ngẫu nhiên trên đồ thị đi từ $i$ đến $j$ với xác suất $w_{ij}/d_i$. Nó khả nghịch, với $\pi(i) = d_i/\operatorname{vol} V$. Vậy $\pi(i) P(i, j) = w_{ij}/\operatorname{vol} V$, và với mỗi tập,
$$ Q(S, \bar S) = \frac{w(S, \bar S)}{\operatorname{vol} V} , \qquad \frac{Q(S, \bar S)}{\min(\pi(S), \pi(\bar S))} = \varphi(S) . $$
Trong hai tập $S$ và $\bar S$, có một tập mang nhiều nhất một nửa khối lượng, và luồng theo hai chiều là như nhau. Vậy giá trị nhỏ nhất trên các tập có khối lượng không vượt quá $\frac12$ bằng giá trị nhỏ nhất trên mọi tập, và $\Phi_* = \varphi(G)$ với bước ngẫu nhiên này.

Các khe cũng trùng nhau. C5 dùng trị riêng thứ hai $\lambda_2(L_{\mathrm{sym}})$ của ma trận Laplace chuẩn hóa, mà các phần tử là các phần tử của $I - A$, với ma trận $A$ của @eq:mixt-symmetrized. Vậy $\lambda_2(L_{\mathrm{sym}}) = 1 - \lambda_2(P) = \gamma$. Bất đẳng thức của C5,
$$ \tfrac12 \lambda_2(L_{\mathrm{sym}}) \le \varphi(G) \le \sqrt{2 \lambda_2(L_{\mathrm{sym}})} , $$
là @thm:spc-cheeger, và với các tên gọi này, nó chính là @thm:mixt-cheeger, được giải ra theo độ dẫn.

Các thừa số 2 cần được chú ý, vì chương này thường lấy bước đi lười. Luồng và khe của nó đều nhỏ đi một nửa: $\Phi_* = \frac12 \varphi(G)$ và $\gamma = \frac12 \lambda_2(L_{\mathrm{sym}})$. Với hình lập phương $\{0, 1\}^3$, C5 có $\varphi = \frac13$ và $\lambda_2 = \frac23$, còn bước đi lười ở đây có $\frac16$ và $\frac13$. Với cả hai bước ngẫu nhiên, khe bằng hai lần độ dẫn.

Hai chương dùng một bất đẳng thức theo hai hướng ngược nhau.

| | C5 | chương này |
| --- | --- | --- |
| cho trước | một đồ thị dữ liệu | một xích mà ai đó cho chạy |
| cần tìm | một tập có độ dẫn nhỏ | một chứng minh rằng không có tập như vậy, hoặc một lời cảnh báo |
| khe nhỏ | tin tốt: đồ thị có hai nhóm | tin xấu: xích chậm |
| chứng minh của nửa khó | cho lát cắt bằng một phép quét (@alg:spc-sweep) | cho một cận của khe |

Chứng minh ở đây giống chứng minh ở đó. Các tập $A_u$ là các tập của phép quét, đọc ra từ vectơ riêng thứ hai bằng một ngưỡng. Vậy vectơ riêng $f_2$ cũng tìm ra chỗ thắt cổ chai của một xích khi không có hình vẽ nào cho thấy nó. Với hai clique, $f_2$ dương trên một clique và âm trên clique kia, và lát cắt tại $0$ là tập tốt nhất. Với phân phối mục tiêu có hai mốt, nó bằng $0$ tại trạng thái $15$ và có dấu khác nhau ở hai phía.
