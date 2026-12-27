---
title: "Bài tập"
source: content/C9-cryptography/09-zero-knowledge/exercises.md
source_hash: "cd24d836"
translator: agent
reviewed_by: ""
---

::: exercise exr:zkpf-hand-run {level=1}
Cho $G_0$ là đồ thị đường đi $0, 1, 2, 3$, và cho $G_1 = \sigma(G_0)$ với $\sigma = (2, 0, 3, 1)$; hoán vị này đưa đỉnh $i$ tới số ở vị trí $i$. Hãy chạy bằng tay một vòng của chứng minh cho đẳng cấu đồ thị ở Mục 9.2, với $\pi = (3, 1, 0, 2)$. Liệt kê các cạnh của $G_1$ và của $H = \pi(G_0)$. Nêu câu trả lời của bên chứng minh với $c = 0$ và với $c = 1$, và kiểm tra cả hai.
:::

::: exercise exr:zkpf-pedersen-open {level=1}
Trong nhóm mẫu, với $g = 4$ và $h = 9$, hãy tính $\mathrm{Com}(3; 10)$, $\mathrm{Com}(4; 20)$ và $\mathrm{Com}(7; 30)$ của @eq:zkpf-pedersen. Kiểm tra rằng tích của hai cam kết đầu là cam kết thứ ba, và giải thích vì sao.
:::

::: exercise exr:zkpf-rounds {level=1}
Chứng minh cho một cách tô 3 màu ở Mục 9.4 chạy trên một đồ thị có 15 cạnh. Tìm số vòng nhỏ nhất đưa sai số đúng đắn xuống dưới $2^{-20}$. So sánh với 402 vòng cho $2^{-40}$ trong @ex:zkpf-petersen.
:::

::: exercise exr:zkpf-leak {level=2}
Trong chứng minh cho các đồ thị không đẳng cấu (@prop:zkpf-non-isomorphism), một bên kiểm chứng $\mathcal{V}^*$ nhận một đồ thị $H$ làm lời khuyên. Bên kiểm chứng này gửi $H$ thay cho $\pi(G_b)$.

1. Bên $\mathcal{V}^*$ biết được gì từ câu trả lời của bên chứng minh trung thực khi $H$ đẳng cấu với $G_0$ hoặc với $G_1$?
2. Giả sử có một bộ mô phỏng cho $\mathcal{V}^*$ theo nghĩa hoàn hảo hoặc thống kê của @def:zkpf-zero-knowledge. Hãy chỉ ra rằng bộ mô phỏng này cho một thuật toán có thời gian kỳ vọng đa thức, mà với $G_0, G_1$ không đẳng cấu và một đồ thị $H$ đẳng cấu với một trong hai đồ thị đó, tìm ra đó là đồ thị nào, chỉ trừ một xác suất không đáng kể.
:::

::: exercise exr:zkpf-parallel {level=2}
Chạy $k$ vòng của chứng minh cho đẳng cấu đồ thị cùng một lúc: bên chứng minh gửi $H_1, \dots, H_k$, bên kiểm chứng gửi $c \in \{0, 1\}^k$, và bên chứng minh trả lời cho mỗi bản sao. Hãy chỉ ra rằng với các đồ thị không đẳng cấu, mọi bên chứng minh qua được với xác suất không vượt quá $2^{-k}$.
:::

::: exercise exr:zkpf-not-both {level=2}
Hãy chứng minh @prop:zkpf-not-both. Với phần thứ nhất, hãy để kẻ tấn công, có thời gian không bị giới hạn, cam kết $m$ một cách trung thực rồi tìm một giá trị mở thứ hai. Vì sao một giá trị mở như vậy phải tồn tại khi tính che giấu là hoàn hảo?
:::

::: exercise exr:zkpf-elgamal-commitment {level=2}
Xét chiếc hộp $\mathrm{Com}_h(m; r) = (g^r, g^m h^r)$ của @eq:zkpf-elgamal-commitment, với $h$ có phân phối đều trong nhóm.

1. Hãy chỉ ra rằng chiếc hộp này ràng buộc hoàn hảo.
2. Biến một kẻ tấn công có lợi thế $\delta$ trong trò chơi che giấu thành một bộ phân biệt cho bài toán Diffie-Hellman quyết định (@def:dlgc-ddh) có lợi thế $\delta$.
:::

::: exercise exr:zkpf-dleq {level=2}
Chứng minh rằng giao thức cho các lôgarit bằng nhau với phép kiểm tra @eq:zkpf-dleq là một giao thức Sigma (@def:zkpf-sigma). Nêu bộ trích xuất và bộ mô phỏng.
:::

::: exercise exr:zkpf-or {level=2}
Hãy chứng minh @prop:zkpf-or. Chỉ ra tính đầy đủ, tính đúng đắn đặc biệt từ hai bản ghi với $e \ne e'$, và bộ mô phỏng. Sau đó chỉ ra rằng các bản ghi của một lần chạy trung thực có cùng phân phối với $b = 0$ và với $b = 1$.
:::

::: exercise exr:zkpf-schwartz-zippel {level=2}
Hãy chứng minh @lem:zkpf-schwartz-zippel bằng quy nạp theo số biến $m$. Viết $f = \sum_{i=0}^{k} f_i X_m^i$ với $f_k \ne 0$, và tách biến cố $f = 0$ thành hai trường hợp: $f_k = 0$ tại $m - 1$ tọa độ đầu, hoặc không.
:::

::: exercise exr:zkpf-compute {level=2}
Viết một chương trình cho bộ mô phỏng của @alg:zkpf-isomorphism với $G_0$ là đồ thị đường đi $0, 1, 2, 3$ và $\sigma = (2, 0, 3, 1)$. Bên kiểm chứng hỏi $c = 1$ khi và chỉ khi $H$ chứa cạnh $01$. Chạy 10000 vòng và đếm các lần thử. So sánh số lần thử trung bình trong một vòng, và số vòng ứng với mỗi bản sao trong 12 bản sao $H$, với các giá trị mà bạn dự đoán.
:::

::: exercise exr:zkpf-squares {level=3}
Cho $N$ là tích của hai số nguyên tố lẻ phân biệt, và cho mệnh đề là một phần tử khả nghịch $x$ modulo $N$ đồng thời là số chính phương modulo $N$, với một nhân chứng $w$ sao cho $w^2 \equiv x$. Bên chứng minh gửi $a = k^2$ với một phần tử khả nghịch $k$ có phân phối đều. Bên kiểm chứng gửi $c \in \{0, 1\}$, và bên chứng minh trả lời $z = k w^c$. Bên kiểm chứng kiểm tra rằng $x$ và $a$ khả nghịch và rằng $z^2 \equiv a x^c$.

1. Hãy chạy vòng này với $N = 77$, $w = 10$, $k = 4$ và $c = 1$.
2. Chỉ ra tính đúng đắn đặc biệt và nêu một bộ mô phỏng như ở Mục 9.2.
3. Hãy chỉ ra rằng $k$ vòng nối tiếp nhau cho một chứng minh không tiết lộ tri thức hoàn hảo với sai số đúng đắn $2^{-k}$.
:::

::: exercise exr:zkpf-weak-fs {level=3}
Hãy tổng quát hóa @ex:zkpf-weak-fs. Giả sử hàm băm của chứng minh các lôgarit bằng nhau chỉ nhận $(a_1, a_2)$.

1. Hãy chỉ ra rằng với mọi $k_1 \ne k_2$ và mọi $z$, nếu $e = H(a_1, a_2) \ne 0$ thì kẻ gian lận của ví dụ tìm được một cặp $(A, B)$ qua được phép kiểm tra mà $\log_g A \ne \log_h B$.
2. Giải thích vì sao chứng minh tính đúng đắn trong @thm:zkpf-fiat-shamir cần $x$ trong đầu vào của $H$.
:::

::: exercise exr:zkpf-vote {level=3}
Ba người bỏ phiếu dùng khóa $h = 1777 = 4^{456}$ của @ex:zkpf-vote. Họ bỏ các lá phiếu $1, 0, 1$ với $r = 300, 17, 600$.

1. Tính ba chiếc hộp của @eq:zkpf-vote và tích của chúng.
2. Cơ quan kiểm phiếu biết $x = 456$. Giải mã tích và tìm tổng các lá phiếu.
3. Cơ quan kiểm phiếu công bố $D = C_1^x$ của chiếc hộp tích. Mệnh đề nào về các lôgarit bằng nhau cho thấy $D$ là đúng, và vì sao mệnh đề đó không để lộ $x$?
:::

::: exercise exr:zkpf-naor {level=3}
Hãy chứng minh @prop:zkpf-naor. Về tính che giấu, biến một kẻ tấn công trong trò chơi che giấu thành một bộ phân biệt cho bộ sinh $G$, bằng một bước lai với một xâu có phân phối đều thay cho $G(s)$.
:::

::: exercise exr:zkpf-gmw-parallel {level=4}
Xét chứng minh cho một cách tô 3 màu ở Mục 9.4 với $k$ bản sao chạy song song: mọi chiếc hộp trong một thông điệp, rồi $k$ cạnh, rồi $k$ giá trị mở.

1. Hãy chỉ ra rằng sai số đúng đắn là $(1 - 1/\lvert E \rvert)^k$.
2. Giả sử các chiếc hộp như trong @thm:zkpf-coloring. Hãy chỉ ra rằng dạng song song không tiết lộ tri thức tính toán đối với bên kiểm chứng trung thực.
3. Giải thích vì sao bộ mô phỏng của @thm:zkpf-coloring cần khoảng $\lvert E \rvert^k$ lần thử với một bên kiểm chứng tính các cạnh của nó từ các chiếc hộp.
:::

::: exercise exr:zkpf-bulletproofs {level=4}
Một bên chứng minh muốn cho thấy rằng một số đã được cam kết $v$ nằm trong $[0, 2^n)$.

1. Gọi $\mathbf{a}$ là vectơ gồm $n$ chữ số nhị phân của $v$. Hãy chỉ ra rằng $v = \langle \mathbf{a}, \mathbf{2}^n \rangle$ với $\mathbf{2}^n = (1, 2, \dots, 2^{n-1})$, và rằng $a_i (a_i - 1) = 0$ với mỗi $i$.
2. Hãy chỉ ra rằng nếu có một chỉ số $i$ mà $a_i (a_i - 1) \ne 0$, thì khi $y \in \mathbb{Z}/q\mathbb{Z}$ có phân phối đều, đẳng thức $\sum_i y^i a_i (a_i - 1) = 0$ xảy ra với xác suất không vượt quá $n/q$.
3. Một chứng minh khoảng gửi một số lượng cố định các phần tử nhóm và các số, rồi chạy @alg:zkpf-inner-product trên các vectơ độ dài $n$. Hãy đếm các phần tử nhóm, và so sánh với $n$ chứng minh, mỗi chứng minh cho thấy một $a_i$ là 0 hoặc 1 bằng @alg:zkpf-or.
:::

::: exercise exr:zkpf-lean {level=2 lean=true}
@lem:zkpf-schwartz-zippel cho một biến trên một trường hữu hạn nói rằng một đa thức khác $0$ có bậc $d$ có nhiều nhất là $d$ nghiệm. Hãy chứng minh điều này trong Lean. Mathlib có `Polynomial.card_roots'`, nói rằng đa tập các nghiệm có nhiều nhất là `p.natDegree` phần tử.

```lean
example {F : Type*} [Field F] [Fintype F] [DecidableEq F]
    (p : Polynomial F) (hp : p ≠ 0) :
    (Finset.univ.filter (fun x => p.eval x = 0)).card ≤ p.natDegree := by
  sorry
```
:::
