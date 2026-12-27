---
title: "Đối đồng điều của bó các hàm chỉnh hình"
source: content/N15-several-complex-variables/10-stein-manifolds/04-stei-dolbeault.md
source_hash: "3b43bfdb"
translator: agent
reviewed_by: ""
---

[[sheaf-cohomology|Đối đồng điều của bó]] được định nghĩa bằng các giải thức nội xạ hoặc giải thức nhão, và không ai tính toán với chúng. Với $\mathcal{O}$, ta muốn có một giải thức bằng các dạng vi phân. Cách này dùng được vì ta có thể nhân các hàm trơn với hàm cắt, nên các bó gồm các đối tượng trơn không có đối đồng điều ở các bậc dương.

::: lemma lem:stei-fine (Các môđun trên các hàm trơn) {lean="none: thư viện có đối đồng điều của bó, nhưng không có kết quả triệt tiêu này"}
Cho $X$ là một đa tạp trơn, $\mathcal{C}^\infty$ là bó các hàm phức trơn trên $X$ và $\mathcal{F}$ là một bó các $\mathcal{C}^\infty$-môđun. Khi đó $H^q(U, \mathcal{F}) = 0$ với mỗi tập mở $U \subseteq X$ và mỗi $q \ge 1$.
:::

::: proof
Đặt $\mathcal{G}(V) = \prod_{x \in V} \mathcal{F}_x$ với $V$ mở. Bó này [[flasque-sheaf|nhão]], nó là một $\mathcal{C}^\infty$-môđun, và nó chứa $\mathcal{F}$. Đặt $\mathcal{Q} = \mathcal{G}/\mathcal{F}$ với phép chiếu $\pi : \mathcal{G} \to \mathcal{Q}$. Ta chỉ ra rằng $\pi : \mathcal{G}(U) \to \mathcal{Q}(U)$ là toàn ánh.

Cho $s \in \mathcal{Q}(U)$. Có một phủ mở $(U_i)$ của $U$ và các lát cắt $g_i \in \mathcal{G}(U_i)$ với $\pi(g_i) = s$ trên $U_i$. Cho $(\chi_i)$ là một phân hoạch đơn vị trơn trên $U$ với $\operatorname{supp}\chi_i \subseteq U_i$ (@thm:pou-partition-exists). Lát cắt $\chi_ig_i$ bằng $0$ trên $U_i \setminus \operatorname{supp}\chi_i$, nên ta có thể mở rộng nó bằng $0$ lên $U$. Tổng $g = \sum_i \chi_ig_i$ là hữu hạn địa phương. Vì $\pi$ tuyến tính trên $\mathcal{C}^\infty$, ta có $\pi(g) = \sum_i \chi_is = s$.

Theo @thm:drvf-flasque, các nhóm $H^q(U, \mathcal{G})$ bằng $0$ với $q \ge 1$. Vậy dãy khớp dài @eq:drvf-sheaf-long cho ta $H^1(U, \mathcal{F}) = 0$ và $H^{q + 1}(U, \mathcal{F}) \cong H^q(U, \mathcal{Q})$ với $q \ge 1$. Bó $\mathcal{Q}$ cũng là một $\mathcal{C}^\infty$-môđun, nên phép quy nạp theo $q$ kết thúc chứng minh.
:::

::: theorem thm:stei-dolbeault (Dolbeault) {lean="none: thư viện không có các dạng kiểu (p, q) trên đa tạp phức"}
Cho $X$ là một đa tạp phức và $p, q \ge 0$. Khi đó
$$ H^q(X, \Omega^p) \cong \frac{\{\omega \in \mathcal{E}^{p, q}(X) : \bar\partial\omega = 0\}}{\bar\partial\mathcal{E}^{p, q - 1}(X)} , $$ {#eq:stei-dolbeault}
trong đó $\mathcal{E}^{p, -1} = 0$. Nói riêng, $H^q(X, \mathcal{O})$ là không gian các dạng $\bar\partial$-đóng kiểu $(0, q)$ modulo các dạng khớp.
:::

::: proof
Xét dãy các bó $0 \to \Omega^p \to \mathcal{E}^{p, 0} \to \mathcal{E}^{p, 1} \to \dots$ với các ánh xạ $\bar\partial$. Theo định nghĩa, $\Omega^p$ là hạt nhân của $\bar\partial$ đầu tiên. Mỗi điểm có một lân cận mà một bản đồ biến lên một đa đĩa, và trên lân cận đó, mỗi dạng đóng kiểu $(p, q)$ với $q \ge 1$ là khớp theo @cor:hart-polydisc. Vậy dãy này khớp trên các thớ. Theo @lem:stei-fine, các bó $\mathcal{E}^{p, q}$ là acyclic. Theo @thm:drvf-acyclic, một giải thức như vậy tính được $H^q(X, \Omega^p)$.
:::

Thương trong @eq:stei-dolbeault là **đối đồng điều Dolbeault** $H^{p, q}(X)$ của $X$. Từ đây ta có ngay $H^q(X, \Omega^p) = 0$ với $q > n$, vì không có dạng nào kiểu $(p, q)$. Với một đa đĩa, @cor:hart-polydisc chỉ ra rằng mọi $H^q$ với $q \ge 1$ đều bằng $0$. Trên một tập mở giả lồi, từ Chương 5 ta biết cách giải phương trình $\bar\partial u = f$, nhưng với $q \ge 2$ các nghiệm của ta không nhất thiết trơn. Một giải thức thứ hai giải quyết vấn đề này.

::: corollary cor:stei-vanishing (Các tập mở giả lồi) {lean="none: dựa trên thm:dbar-higher"}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập giả lồi. Khi đó $H^q(\Omega, \mathcal{O}) = 0$ với mọi $q \ge 1$.
:::

::: proof
Với $V \subseteq \Omega$ mở, gọi $\mathcal{L}^q(V)$ là không gian các dạng $u$ kiểu $(0, q)$ trên $V$ sao cho các hệ số của $u$, và các hệ số của $\bar\partial u$ theo nghĩa phân bố, thuộc $L^2_{\mathrm{loc}}(V)$. Đây là một bó. Bó này là một $\mathcal{C}^\infty$-môđun, vì
$$ \bar\partial(\chi u) = \bar\partial\chi \wedge u + \chi\,\bar\partial u . $$ {#eq:stei-product}
Để chứng minh công thức này cho các phân bố, cho $v \in L^2_{\mathrm{loc}}(V)$ và cho $\beta$ là một hàm thử. Khi đó
$$ -\int \chi v \, \bar\partial_j\beta \, d\lambda = -\int v \, \bar\partial_j(\chi\beta) \, d\lambda + \int v \, (\bar\partial_j\chi)\beta \, d\lambda = \langle \chi\,\bar\partial_jv + (\bar\partial_j\chi)v, \, \beta\rangle . $$

Dãy $0 \to \mathcal{O} \to \mathcal{L}^0 \to \mathcal{L}^1 \to \dots$ là khớp. Tại $\mathcal{L}^0$, đây là @lem:dbar-weyl: một hàm trong $L^2_{\mathrm{loc}}$ với $\bar\partial u = 0$ là hàm chỉnh hình. Tại $\mathcal{L}^q$ với $1 \le q \le n$, cho $f$ là một lát cắt đóng trên một hình cầu. Hình cầu này giả lồi, nên theo @cor:dbar-local có $u$ với các hệ số trong $L^2_{\mathrm{loc}}$ và $\bar\partial u = f$. Do đó $u$ là một lát cắt của $\mathcal{L}^{q - 1}$. Với $q > n$, bó này bằng $0$.

Theo @lem:stei-fine và @thm:drvf-acyclic, $H^q(\Omega, \mathcal{O})$ là không gian các phần tử đóng của $\mathcal{L}^q(\Omega)$ modulo $\bar\partial\mathcal{L}^{q - 1}(\Omega)$. Bây giờ ta áp dụng @cor:dbar-local trên chính $\Omega$. Hệ quả này nói rằng thương đó bằng $0$.
:::

Cả hai giải thức tính cùng một nhóm. Vậy bây giờ @thm:stei-dolbeault cho ta nhiều hơn những gì ta thấy ban đầu ở hệ quả: với mỗi $q \ge 1$ và mỗi dạng đóng *trơn* $f$ kiểu $(0, q)$ trên $\Omega$, có một $u$ *trơn* sao cho $\bar\partial u = f$.

## Hai phép tính bằng chuỗi Laurent

Theo @thm:plsh-holomorphy, mỗi miền chỉnh hình đều giả lồi. Nói riêng, các tích của những tập mở trong $\mathbb{C}$ đều giả lồi. Nếu mọi tập của một phủ và mọi giao hữu hạn của chúng đều song chỉnh hình với các tập mở giả lồi, thì phức của phủ này tính được $H^q$ theo @cor:grss-leray-cover. Với một phủ gồm $U$ và $V$, điều này có nghĩa là
$$ H^1(U \cup V, \mathcal{O}) \cong \mathcal{O}(U \cap V)/\bigl(\mathcal{O}(U) + \mathcal{O}(V)\bigr) , \qquad H^q(U \cup V, \mathcal{O}) = 0 \quad (q \ge 2) . $$ {#eq:stei-two-sets}

::: example ex:stei-projective-line (Đường thẳng xạ ảnh)
Phủ $\mathbb{P}^1$ bằng $U = \mathbb{C}$ với tọa độ $z$ và $V = \mathbb{P}^1 \setminus \{0\}$ với tọa độ $1/z$. Cả hai đều là bản sao của $\mathbb{C}$. Một hàm trên $U \cap V = \mathbb{C} \setminus \{0\}$ là một chuỗi Laurent $\sum_k c_kz^k$. Phần với $k \ge 0$ chỉnh hình trên $U$, và phần với $k < 0$ chỉnh hình trên $V$. Vậy $H^1(\mathbb{P}^1, \mathcal{O}) = 0$. Định lý B sẽ nói rằng các nhóm như vậy bằng $0$ trên một đa tạp Stein. Ở đây nhóm này bằng $0$ mặc dù $\mathbb{P}^1$ không phải là đa tạp Stein.
:::

::: example ex:stei-punctured (Mặt phẳng bỏ đi gốc tọa độ)
Cho $\Omega = \mathbb{C}^2 \setminus \{0\}$, $U = \{z \ne 0\}$ và $V = \{w \ne 0\}$. Theo @thm:hart-laurent, mỗi $f \in \mathcal{O}(U \cap V)$ là một chuỗi
$$ f = \sum_{(i, j) \in \mathbb{Z}^2} c_{ij}z^iw^j $$ {#eq:stei-laurent}
hội tụ chuẩn tắc trên mỗi tập con compact của $\{zw \ne 0\}$. Các số hạng với $j \ge 0$ hội tụ chuẩn tắc trên các tập con compact của $U$, vì $|w|^j$ tăng theo $|w|$. Vậy tổng của chúng thuộc $\mathcal{O}(U)$. Tương tự, các số hạng với $i \ge 0$ và $j < 0$ có tổng thuộc $\mathcal{O}(V)$. Ngược lại, các hàm của $\mathcal{O}(U)$ chỉ có các số hạng với $j \ge 0$, và các hàm của $\mathcal{O}(V)$ chỉ có các số hạng với $i \ge 0$. Các hệ số là duy nhất. Vậy @eq:stei-two-sets cho ta
$$ H^1(\Omega, \mathcal{O}) \cong \Bigl\{\sum_{i, j \ge 1} c_{ij}z^{-i}w^{-j} \text{ hội tụ với mọi } z, w \ne 0\Bigr\} . $$ {#eq:stei-punctured}
Các số mũ được vẽ trong @fig:stei-punctured. Các lớp của $z^{-i}w^{-j}$ với $i, j \ge 1$ độc lập tuyến tính, nên nhóm này có số chiều vô hạn. Mỗi lớp được cho bởi một hàm là giới hạn đều địa phương của các tổng hữu hạn các đơn thức này. Nói riêng, lớp của $1/(zw)$ trong @ex:stei-obstruction khác $0$. Điều này chứng minh lần nữa rằng $a_1z + a_2w = 1$ không có nghiệm trên $\Omega$.

Dạng nào ứng với $1/(zw)$ trong @thm:stei-dolbeault? Với $N = |z|^2 + |w|^2$ ta có
$$ \frac{1}{zw} = \frac{\bar w}{zN} + \frac{\bar z}{wN} , \qquad \bar\partial\Bigl(\frac{\bar w}{zN}\Bigr) = -\bar\partial\Bigl(\frac{\bar z}{wN}\Bigr) = \frac{\bar z \, d\bar w - \bar w \, d\bar z}{N^2} . $$ {#eq:stei-kernel}
Số hạng thứ nhất trơn trên $U$ và số hạng thứ hai trơn trên $V$. Vậy lớp này ứng với dạng trong @eq:hart-form, sai khác một dấu phụ thuộc vào các quy ước. Ở đó ta đã thấy bằng một cách khác rằng dạng này không phải là $\bar\partial u$ với bất kỳ $u$ nào.
:::

::: figure fig:stei-punctured {fig=n15-stei-punctured width=0.7}
Các số mũ $(i, j)$ của các đơn thức Laurent $z^iw^j$. Các đơn thức với $j \ge 0$ chỉnh hình trên $U = \{z \ne 0\}$, các đơn thức với $i \ge 0$ chỉnh hình trên $V = \{w \ne 0\}$. Chỉ còn lại các chấm tô đặc trong góc phần tư $i, j \le -1$. Chúng cho ta $H^1(\mathbb{C}^2 \setminus \{0\}, \mathcal{O})$.
:::

::: check chk:stei-dolbeault
1. Vì sao @lem:stei-fine không áp dụng được cho $\mathcal{O}$ trên một đa tạp phức?
2. Tìm lớp trong $H^1(\mathbb{C}^2 \setminus \{0\}, \mathcal{O})$ của hàm $(z + w)^2/(z^2w^2)$ trên $\{zw \ne 0\}$.
3. Tính $H^2(\mathbb{P}^1, \mathcal{O})$ và $H^2(\mathbb{C}^2 \setminus \{0\}, \mathcal{O})$.
:::
