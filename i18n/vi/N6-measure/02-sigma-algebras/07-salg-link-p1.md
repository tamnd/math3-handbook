---
title: "Liên kết: xác suất trên đường thẳng và mặt phẳng"
source: content/N6-measure/02-sigma-algebras/07-salg-link-p1.md
source_hash: "e6dc51b4"
translator: agent
reviewed_by: ""
---

Mục này chứng minh ba kết quả mà P1 đã phát biểu và để lại cho tập này. Các chương sau không phụ thuộc vào nó.

## Xác suất trên đường thẳng và mặt phẳng {#sec:salg-probability link=P1}

Một [[probability-space|không gian xác suất]] $(\Omega, \mathcal{F}, \mathbb{P})$ của P1 (@def:probability-space) là một không gian độ đo với $\mathbb{P}(\Omega) = 1$, và [[sigma-algebra|σ-đại số]] các biến cố của nó (@def:sigma-algebra) là một σ-đại số theo nghĩa của @def:salg-sigma-algebra. Vậy mọi điều trong chương này đều đúng cho xác suất. Đặc biệt định lý duy nhất cho ba chứng minh mà P1 còn để ngỏ.

Kết quả thứ nhất là nửa về tính duy nhất của @thm:uniform-interval-exists: có nhiều nhất một xác suất $\mathbb{P}$ trên $\mathcal{B}([0, 1])$ với $\mathbb{P}([c, d]) = d - c$ với $0 \le c \le d \le 1$. Các khoảng đóng trong $[0, 1]$, cùng với $\emptyset$, tạo thành một π-hệ chứa $[0, 1]$. Chúng sinh ra $\mathcal{B}([0, 1])$: một tập mở của $[0, 1]$ là một hợp đếm được các khoảng mở trong $[0, 1]$, và mỗi khoảng ấy là một hợp đếm được các khoảng đóng. Hai xác suất như vậy bằng nhau trên π-hệ này, nên chúng bằng nhau theo @thm:salg-uniqueness. Chương 3 chứng minh rằng một xác suất như vậy tồn tại.

Kết quả thứ hai là @thm:rv-uniqueness: hai xác suất $\mu$ và $\nu$ trên $\mathcal{B}(\mathbb{R})$ với $\mu((-\infty, x]) = \nu((-\infty, x])$ với mọi $x$ thì bằng nhau. Đây là khẳng định thứ hai của @cor:salg-line. Theo cách nói của P1, một [[distribution-function|hàm phân phối]] xác định [[distribution|phân phối]] (@def:distribution), như khung bên phải của @fig:salg-uniqueness gợi ý.

Kết quả thứ ba là @thm:jd-joint-cdf-determines, cho một [[random-vector|vectơ ngẫu nhiên]] $(X, Y)$ với [[joint-distribution-function|hàm phân phối đồng thời]] $F_{X,Y}$ (@def:joint-cdf). Các góc phần tư $Q(x, y) = (-\infty, x] \times (-\infty, y]$ tạo thành một π-hệ, vì $Q(x, y) \cap Q(x', y') = Q(\min(x, x'), \min(y, y'))$. Chúng sinh ra $\mathcal{B}(\mathbb{R}^2)$. Mỗi góc phần tư là tập đóng, nên nó là một tập Borel. Ngược lại, với $a < b$ và $c < d$,
$$ (a, b] \times (c, d] = \big(Q(b, d) \setminus Q(a, d)\big) \setminus \big(Q(b, c) \setminus Q(a, c)\big) , $$
nên các hộp nằm trong σ-đại số sinh bởi các góc phần tư, và do đó $\mathcal{B}(\mathbb{R}^2)$ cũng vậy, theo @prop:salg-dyadic. Phân phối đồng thời $B \mapsto \mathbb{P}((X, Y) \in B)$ là một xác suất trên $\mathcal{B}(\mathbb{R}^2)$. Giá trị của nó trên $Q(x, y)$ là $F_{X,Y}(x, y)$. Vậy hai vectơ ngẫu nhiên có cùng hàm phân phối đồng thời thì có cùng phân phối đồng thời, theo @thm:salg-uniqueness.

Khẳng định cuối cùng liên quan đến các nhóm biến độc lập. P1 chỉ chứng minh khẳng định tiếp theo cho các biến rời rạc, và nói sau @prop:jd-functions-independent rằng nó đúng tổng quát nhờ định lý duy nhất. Sau đây là chứng minh.

Cho $X_1, \dots, X_n$ là [[independent-random-variables|các biến ngẫu nhiên độc lập]] (@def:independent-random-variables), cho $1 \le k < n$, và đặt $V = (X_1, \dots, X_k)$ và $W = (X_{k+1}, \dots, X_n)$. Trước hết, $\{V \in B\}$ là một biến cố với mỗi tập Borel $B \subseteq \mathbb{R}^k$. Thật vậy, các tập $B$ với $\{V \in B\} \in \mathcal{F}$ tạo thành một σ-đại số, vì $\{V \in B^c\} = \{V \in B\}^c$ và $\{V \in \bigcup_j B_j\} = \bigcup_j \{V \in B_j\}$. Nó chứa mỗi hộp, vì $\{V \in (a_1, b_1] \times \dots \times (a_k, b_k]\} = \bigcap_i \{a_i < X_i \le b_i\}$, và do đó nó chứa $\mathcal{B}(\mathbb{R}^k)$ theo @prop:salg-dyadic.

Bây giờ ta chứng minh rằng
$$ \mathbb{P}(V \in B, \ W \in C) = \mathbb{P}(V \in B) \, \mathbb{P}(W \in C) $$
với mọi tập Borel $B \subseteq \mathbb{R}^k$ và $C \subseteq \mathbb{R}^{n-k}$. Với các tích $B = B_1 \times \dots \times B_k$ và $C = B_{k+1} \times \dots \times B_n$ của các tập Borel của $\mathbb{R}$, đây là công thức tích của tính độc lập. Ta dùng nó ba lần: cho cả $n$ tập, và với $B_i = \mathbb{R}$ cho các chỉ số của $W$, rồi của $V$. Các tích của các tập Borel tạo thành một π-hệ trong $\mathbb{R}^k$, vì $(B_1 \times \dots \times B_k) \cap (B_1' \times \dots \times B_k') = (B_1 \cap B_1') \times \dots \times (B_k \cap B_k')$. Nó chứa $\mathbb{R}^k$ và các hộp, nên nó sinh ra $\mathcal{B}(\mathbb{R}^k)$.

Bước 1. Cố định một tích $C$. Hai hàm $B \mapsto \mathbb{P}(V \in B, W \in C)$ và $B \mapsto \mathbb{P}(V \in B) \, \mathbb{P}(W \in C)$ là các độ đo hữu hạn trên $\mathcal{B}(\mathbb{R}^k)$. Chúng bằng nhau trên các tích, và trên $\mathbb{R}^k$. Theo @thm:salg-uniqueness, chúng bằng nhau trên mọi tập Borel $B$.

Bước 2. Cố định một tập Borel $B \subseteq \mathbb{R}^k$. Theo bước 1, hai độ đo $C \mapsto \mathbb{P}(V \in B, W \in C)$ và $C \mapsto \mathbb{P}(V \in B) \, \mathbb{P}(W \in C)$ bằng nhau trên các tích của các tập Borel của $\mathbb{R}^{n-k}$, nên chúng bằng nhau trên mọi tập Borel $C$.

Cuối cùng, cho $G : \mathbb{R}^k \to \mathbb{R}$ và $H : \mathbb{R}^{n-k} \to \mathbb{R}$ là các hàm mà $G^{-1}(D)$ và $H^{-1}(D)$ là các tập Borel với mọi tập Borel $D \subseteq \mathbb{R}$, chẳng hạn các hàm liên tục. Khi đó $\{G(V) \in D\} = \{V \in G^{-1}(D)\}$, và tương tự cho $H$, nên $G(V)$ và $H(W)$ độc lập. Đây là khẳng định về việc nhóm biến của @prop:jd-functions-independent mà không có chữ "rời rạc". Chương 4 gọi các hàm $G$ và $H$ như vậy là các hàm đo được Borel, và P3 dùng cùng hai bước này cho các σ-đại số độc lập.
