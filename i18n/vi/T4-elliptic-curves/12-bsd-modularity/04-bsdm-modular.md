---
title: "Các dạng modula"
source: content/T4-elliptic-curves/12-bsd-modularity/04-bsdm-modular.md
source_hash: "a2e9ad2f"
translator: agent
reviewed_by: ""
---

Vì sao $L(E, s)$ nên thác triển được ra ngoài $\operatorname{Re} s > 3/2$? Với $\zeta$, câu trả lời trong N5 là một hàm theta. Với một đường cong, câu trả lời là một hàm trên nửa mặt phẳng trên $\mathbb{H}$ có một tính đối xứng dưới một nhóm con của nhóm modula (@def:ell-modular-group).

## Nhóm Gamma_0(N)

Cho $N \ge 1$. Các ma trận của $\mathrm{SL}_2(\mathbb{Z})$ đồng dư với $I$ theo môđun $N$ tạo thành hạt nhân $\Gamma(N)$ của ánh xạ rút gọn vào $\mathrm{SL}_2(\mathbb{Z}/N\mathbb{Z})$. Một nhóm con của $\mathrm{SL}_2(\mathbb{Z})$ chứa $\Gamma(N)$ với một $N$ nào đó được gọi là một **nhóm con đồng dư**. Nhóm mà ta cần là
$$ \Gamma_0(N) = \Bigl\{ \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z}) : N \mid c \Bigr\} . $$
Nó là một nhóm con, vì phần tử góc dưới bên trái của một tích là $ca' + dc'$, và nó chứa $\Gamma(N)$. Nó cũng chứa $T$ và $-I$, nhưng không chứa $S$ khi $N > 1$.

Với một số nguyên tố $p$, chỉ số của $\Gamma_0(p)$ trong $\mathrm{SL}_2(\mathbb{Z})$ là $p + 1$. Để thấy điều này, ta gửi $\gamma = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ tới điểm $(c : d)$ của đường thẳng xạ ảnh $\mathbb{P}^1(\mathbb{F}_p)$. Điểm này xác định, vì $ad - bc = 1$ làm cho $c$ và $d$ nguyên tố cùng nhau. Nghịch đảo của $\gamma$ là $\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$, nên phần tử góc dưới bên trái của $\gamma'\gamma^{-1}$ là $c'd - d'c$. Do đó $\gamma'\gamma^{-1} \in \Gamma_0(p)$ đúng khi $(c' : d') = (c : d)$. Vậy các lớp kề phải $\Gamma_0(p)\gamma$ tương ứng với các điểm được chạm tới. Mọi điểm đều được chạm tới, vì một cặp nguyên tố cùng nhau $(c, d)$ là hàng dưới của một ma trận của $\mathrm{SL}_2(\mathbb{Z})$. Và $\mathbb{P}^1(\mathbb{F}_p)$ có $p + 1$ điểm.

Với $p = 11$, mười hai điểm là $(0 : 1)$ và $(1 : j)$ với $-5 \le j \le 5$. Các ma trận
$$ I \quad \text{and} \quad ST^j = \begin{pmatrix} 0 & -1 \\ 1 & j \end{pmatrix} , \qquad ST^j\tau = \frac{-1}{\tau + j} , $$
có các hàng dưới này, nên chúng đại diện cho mười hai lớp kề. Cho $F$ là miền cơ bản của $\mathrm{SL}_2(\mathbb{Z})$ (@prop:ell-fundamental-domain). Mọi $\tau \in \mathbb{H}$ đều có dạng $g\tau_0$ với $g \in \mathrm{SL}_2(\mathbb{Z})$ và $\tau_0 \in F$. Viết $g = h\gamma_i$ với $h \in \Gamma_0(11)$ và $\gamma_i$ là một trong mười hai đại diện, ta thấy $\tau$ tương đương dưới $\Gamma_0(11)$ với $\gamma_i\tau_0$. Vậy
$$ D = F \cup \bigcup_{j = -5}^{5} ST^jF $$
chứa một điểm của mọi quỹ đạo của $\Gamma_0(11)$. Ngược lại, cho $\tau_0, \tau_1$ là các điểm trong của $F$ với $h\gamma_i\tau_0 = \gamma_k\tau_1$ với một $h \in \Gamma_0(11)$ nào đó. Theo @prop:ell-fundamental-domain, $\tau_0 = \tau_1$, và một điểm trong của $F$ chỉ được cố định bởi $\pm I$ [@diamond2005, Chapter 2]. Vậy $\gamma_k^{-1}h\gamma_i = \pm I$, và $\gamma_i$, $\gamma_k$ nằm trong cùng một lớp kề. Khi đó $i = k$, và các mảnh của $D$ không chồng lên nhau. @fig:bsdm-upper-half-plane vẽ $D$. Nó chỉ gặp đường thẳng thực tại $0$, và cùng với $\infty$, đó là các cusp của $\Gamma_0(11)$.

::: figure fig:bsdm-upper-half-plane {fig=t4-bsdm-upper-half-plane width=0.9}
Một miền cơ bản của $\Gamma_0(11)$ trong $\mathbb{H}$. Nó là hợp của 12 mảnh: miền cơ bản $F$ của $\mathrm{SL}_2(\mathbb{Z})$, tô đậm hơn, và 11 ảnh $ST^jF$ của nó với $-5 \le j \le 5$, dồn về phía cusp $0$. Mảnh $F$ chạy lên tới cusp $\infty$ và được vẽ tới $\operatorname{Im} \tau = 1.75$. Đĩa trắng tại $0$ là ảnh của phần bị bỏ đi.
:::

## Dạng modula và dạng cusp

Với $\gamma = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ và một hàm $f$ trên $\mathbb{H}$, ta viết $j(\gamma, \tau) = c\tau + d$.

::: definition def:bsdm-modular-form (Dạng modula trọng số 2)
Cho $N \ge 1$. Một **dạng modula** trọng số 2 cho $\Gamma_0(N)$ là một hàm chỉnh hình $f$ trên $\mathbb{H}$ sao cho

(a) $f(\gamma\tau) = j(\gamma, \tau)^2 f(\tau)$ với mọi $\gamma \in \Gamma_0(N)$ và $\tau \in \mathbb{H}$;

(b) với mọi $\gamma \in \mathrm{SL}_2(\mathbb{Z})$, hàm $j(\gamma, \tau)^{-2}f(\gamma\tau)$ bị chặn trên $\operatorname{Im}\tau \ge 1$.

Chúng tạo thành một không gian vectơ phức $M_2(\Gamma_0(N))$.
:::

Điều kiện (b) kiểm soát $f$ gần mọi cusp: $\gamma$ chuyển $\infty$ tới cusp $\gamma\infty = a/c$, nên $j(\gamma, \tau)^{-2}f(\gamma\tau)$ gần $\infty$ mô tả $f$ gần $a/c$. Vì $T \in \Gamma_0(N)$ và $j(T, \tau) = 1$, điều kiện (a) cho $f(\tau + 1) = f(\tau)$. Đặt $q = e^{2\pi i\tau}$; ánh xạ này gửi $\mathbb{H}$ lên đĩa thủng $0 < |q| < 1$ và đồng nhất $\tau$ với $\tau + 1$. Vậy $f(\tau) = \tilde{f}(q)$ với một hàm chỉnh hình $\tilde{f}$ trên đĩa thủng. Theo (b) với $\gamma = I$, $\tilde{f}$ bị chặn gần $q = 0$, và định lý Riemann về kỳ dị bỏ được trong N5 thác triển nó qua 0. Chuỗi Taylor của nó cho khai triển $q$
$$ f(\tau) = \sum_{n \ge 0} b_n q^n , $$ {#eq:bsdm-q-expansion}
hội tụ với mọi $\tau \in \mathbb{H}$.

::: definition def:bsdm-cusp-form (Dạng cusp trọng số 2)
Một **dạng cusp** trọng số 2 cho $\Gamma_0(N)$ là một dạng modula $f$ mà $j(\gamma, \tau)^{-2}f(\gamma\tau) \to 0$ khi $\operatorname{Im}\tau \to \infty$, với mọi $\gamma \in \mathrm{SL}_2(\mathbb{Z})$. Chúng tạo thành một không gian con $S_2(\Gamma_0(N))$ của $M_2(\Gamma_0(N))$.
:::

Với $\gamma = I$, điều kiện nói rằng $b_0 = 0$, và các $\gamma$ khác cho cùng điều kiện đó tại các cusp khác. Các không gian này hữu hạn chiều, và ta trích dẫn hai sự kiện [@diamond2005, Chapter 3]:
$$ S_2(\Gamma_0(N)) = 0 \quad \text{for } 1 \le N \le 10 , \qquad \dim S_2(\Gamma_0(11)) = 1 . $$ {#eq:bsdm-small-levels}
Số chiều là giống của một mặt Riemann dựng từ $\Gamma_0(N)$, như Mục 12.5 nhắc lại.

## Dạng có mức 11

Không gian $S_2(\Gamma_0(11))$ được sinh bởi
$$ f_{11}(\tau) = q\prod_{n \ge 1}(1 - q^n)^2(1 - q^{11n})^2 = \sum_{n \ge 1} b_n q^n , $$ {#eq:bsdm-f11}
dựng từ hàm eta Dedekind tại $\tau$ và $11\tau$ [@diamond2005, Chapter 3]. Ta trích dẫn điều này. Nhân các nhân tử ra ta được các hệ số nguyên, và hai mươi hệ số đầu tiên là $1, -2, -1, 2, 1, 2, -2, 0, -2, -2, 1, -2, 4, 4, -1, -4, -2, 4, 0, 2$.

Tính tay, hệ số của $q^2$ đến từ $q \cdot (-2q)$, số hạng bậc 1 của $(1 - q)^2 = 1 - 2q + q^2$, nên $b_2 = -2$. Hệ số của $q^3$ là hệ số của $q^2$ trong $(1 - q)^2(1 - q^2)^2$, tức là $1 - 2 = -1$. Bây giờ ta đếm các điểm của 11a3, $y^2 + y = x^3 - x^2$. Theo môđun 2, vế phải bằng $0$ tại $x = 0$ và $x = 1$, và $y^2 + y = 0$ có các nghiệm $0$ và $1$, nên tính cả $O$ có 5 điểm và $a_2 = 3 - 5 = -2$. Theo môđun 3, vế phải bằng $0$, $0$, $1$ tại $x = 0, 1, 2$. Hai giá trị đầu mỗi giá trị cho hai giá trị của $y$, và $y^2 + y = 1$ vô nghiệm, vì biệt thức $5 \equiv 2$ của nó không là số chính phương. Vậy có 5 điểm và $a_3 = 4 - 5 = -1$. Các hệ số trùng nhau.

::: proposition prop:bsdm-level-11 (Đường cong có độ dẫn 11 và dạng có mức 11)
Cho $E$ là $y^2 + y = x^3 - x^2$, với các hệ số $a_n$, và cho $b_n$ là các hệ số của @eq:bsdm-f11. Khi đó $b_n = a_n$ với $1 \le n < 100$.
:::

::: proof
Đây là một phép tính hữu hạn trên các số nguyên. Nhân @eq:bsdm-f11 ra theo môđun $q^{100}$, việc này chỉ cần các nhân tử với $n \le 99$. Đếm các điểm của $E$ theo môđun từng số nguyên tố $p < 100$ để có $a_p$, với $a_{11} = 1$ từ rút gọn nhân tách của Mục 12.2. Sau đó dựng $a_n$ với $n < 100$ nhờ @prop:bsdm-local-factor và tính nhân tính. Phép kiểm thử `TestLevelEleven` của `examples/T4/lseries` so sánh hai danh sách và thấy chúng bằng nhau.
:::

@fig:bsdm-q-expansion cho thấy sự trùng khớp tại các số nguyên tố. Đẳng thức với mọi $n$ là trường hợp $N = 11$ của định lý modula ở Mục 12.5. Điều này đã được biết từ lâu trước đó, nhờ cách dựng Eichler-Shimura dưới đây.

::: figure fig:bsdm-q-expansion {fig=t4-bsdm-q-expansion width=0.9}
Các hệ số $b_p$ của dạng cusp có mức 11 (các cột) và các số $a_p = p + 1 - N_p$ của đường cong $y^2 + y = x^3 - x^2$ (các chấm), với 25 số nguyên tố $p < 100$. Chúng trùng nhau tại mọi số nguyên tố, kể cả $a_{11} = 1$. Các đường cong màu xám là $\pm 2\sqrt{p}$.
:::

## Từ dạng tới đường cong và ngược lại

Các hệ số của $f_{11}$ có tính nhân tính. Hecke định nghĩa các toán tử $T_n$ trên $S_2(\Gamma_0(N))$, và một vectơ riêng chung với $b_1 = 1$ có các hệ số nhân tính với hệ thức truy hồi của @prop:bsdm-local-factor. Một *dạng mới* là một dạng riêng như vậy không đến từ một mức thấp hơn. Eichler và Shimura chứng minh rằng một dạng mới $f \in S_2(\Gamma_0(N))$ với các hệ số nguyên cho một đường cong eliptic $E_f$ trên $\mathbb{Q}$ với $a_p(E_f) = b_p$ với mọi số nguyên tố $p \nmid N$. Việc độ dẫn của nó là $N$, và $a_p(E_f) = b_p$ với mọi $p$, là nhờ Igusa và Carayol [@diamond2005, Chapter 8]. Đường cong này là một thương của mặt Riemann của $\Gamma_0(N)$.

Vậy các dạng cho các đường cong, và Mục 12.5 đi theo chiều ngược lại. Một đường cong $E$ là *modula* nếu có một dạng mới $f$ có mức $N$ với $a_n = b_n$ với mọi $n$, trong đó $N$ là độ dẫn của $E$.

Với một đường cong modula, phương trình hàm đến từ $\tau \mapsto -1/(N\tau)$, ánh xạ chuẩn hóa $\Gamma_0(N)$. Một dạng mới thỏa mãn
$$ f\Bigl(\frac{-1}{N\tau}\Bigr) = \varepsilon N\tau^2 f(\tau) $$ {#eq:bsdm-fricke}
với một dấu $\varepsilon = \pm 1$ [@diamond2005, Chapter 5]. Đặt $\tau = it/\sqrt{N}$ với $t > 0$. Khi đó $-1/(N\tau) = i/(t\sqrt{N})$ và $N\tau^2 = -t^2$. Hàm $f(it/\sqrt{N}) = \sum b_n e^{-2\pi nt/\sqrt{N}}$ là chuỗi theta $g(t)$ của Mục 12.2, và @eq:bsdm-fricke trở thành $g(1/t) = -\varepsilon\,t^2 g(t)$. Đây là @eq:bsdm-theta-identity với $w = -\varepsilon$. Theo lập luận của Hecke ở Mục 12.2, @thm:bsdm-continuation suy ra từ tính modula. Với 37a, $S_2(\Gamma_0(37))$ có số chiều 2 và chứa một dạng mới với các $a_n$ của 37a [@cremona1997].

::: check chk:bsdm-modular
1. Ma trận $\begin{pmatrix} 3 & 1 \\ 11 & 4 \end{pmatrix}$ có thuộc $\Gamma_0(11)$ không? Đại diện lớp kề nào, $I$ hay $ST^j$, nằm cùng lớp kề với $\begin{pmatrix} 2 & 1 \\ 3 & 2 \end{pmatrix}$?
2. Chỉ số của $\Gamma_0(37)$ trong $\mathrm{SL}_2(\mathbb{Z})$ là bao nhiêu?
3. Hãy dùng hai mươi hệ số ở trên để kiểm tra $b_4 = b_2^2 - 2$ và $b_6 = b_2b_3$.
:::
