---
title: Độ đo Lebesgue trên $\mathbb{R}^n$
source: content/N6-measure/03-lebesgue-measure/07-omeas-rn.md
source_hash: "8cd027f0"
translator: agent
reviewed_by: ""
---

Mọi điều đã làm đến giờ đều chạy được trong $\mathbb{R}^n$ với các hộp thay cho các khoảng. Một hộp là một tích $B = I_1 \times \dots \times I_n$ của các khoảng bị chặn, có thể tích $|B| = \ell(I_1) \cdots \ell(I_n)$.

## Độ đo ngoài và các hộp

Độ đo ngoài Lebesgue của $E \subseteq \mathbb{R}^n$ là
$$ m^*(E) = \inf \Big\{ \sum_k |B_k| : B_k \text{ là các hộp mở}, \ E \subseteq \bigcup_k B_k \Big\}, $$ {#eq:omeas-outer-rn}
và một tập là đo được Lebesgue nếu nó qua phép thử của Carathéodory với $m^*$ này. Chứng minh của @prop:omeas-outer-properties dùng được nguyên văn, nên $m^*$ là một độ đo ngoài, và @thm:omeas-caratheodory cho $\sigma$-đại số $\mathcal{L}(\mathbb{R}^n)$ cùng độ đo $m$ trên nó. Khi số chiều quan trọng, ta viết $m_n$.

Việc mới cần làm là bản tương tự của @thm:omeas-interval. Trong mặt phẳng, phủ $Q = [0, 2] \times [0, 1]$ bằng các hình chữ nhật mở $(-0.1, 1.2) \times (-0.1, 1.1)$ và $(0.9, 2.1) \times (-0.2, 1.2)$. Các đường thẳng đi qua mọi cạnh cắt mặt phẳng thành các ô. Một ô không thể nửa trong nửa ngoài một hình chữ nhật phủ, nên mỗi ô của $Q$ nằm trong một hình chữ nhật phủ nào đó. Diện tích của $Q$ là tổng diện tích các ô của nó, và mỗi ô được đếm ít nhất một lần trong diện tích của các hình chữ nhật phủ. Vậy các diện tích này cộng lại được ít nhất $2$.

::: proposition prop:omeas-box
Với mọi hộp $B \subseteq \mathbb{R}^n$, mở, đóng hay không phải cả hai, $m^*(B) = |B|$.
:::

::: proof
Cho $Q$ là một hộp đóng. Phóng to $Q$ một chút ta được một hộp mở có thể tích gần $|Q|$, nên $m^*(Q) \le |Q|$. Bây giờ cho các hộp mở $B_k$ phủ $Q$. Theo định lý Heine-Borel, hữu hạn hộp trong số đó, $B_1, \dots, B_N$, phủ $Q$. Trong mỗi tọa độ $i$, liệt kê mọi đầu mút của các cạnh thứ $i$ của $Q, B_1, \dots, B_N$. Các điểm này cắt $\mathbb{R}$ thành các khoảng, và tích của chúng cắt $\mathbb{R}^n$ thành các ô. Mỗi ô là một tích của các khoảng nằm giữa các điểm liên tiếp trong danh sách, nên với mỗi hộp $B_j$, ô mở hoặc nằm trong $B_j$ hoặc rời với nó. Mỗi ô của $Q$ có một điểm thuộc một $B_j$ nào đó, nên ô đó nằm trong bao đóng của $B_j$. Thể tích cộng tính trên các ô của một hộp: khai triển $\prod_i \ell(I_i) = \prod_i \sum_r \ell(I_{i,r})$. Do đó
$$ |Q| = \sum_{\text{các ô } P \subseteq Q} |P| \le \sum_{j=1}^{N} \ \sum_{\text{các ô } P \subseteq \overline{B_j}} |P| = \sum_{j=1}^{N} |B_j|. $$
Vậy $m^*(Q) = |Q|$. Mọi hộp $B$ nằm giữa hai hộp đóng có thể tích gần $|B|$, từ đó $m^*(B) = |B|$.
:::

Chứng minh của @lem:omeas-half-line dùng được cho các nửa không gian $\{x : x_i > a\}$, vì một siêu phẳng $x_i = a$ cắt mỗi hộp thành hai hộp có tổng thể tích bằng thể tích hộp ban đầu. Mọi tập mở là một hợp đếm được của các hộp mở có các đỉnh hữu tỉ, nên mọi tập Borel đều đo được, và $m(B) = |B|$ với mọi hộp. Chứng minh của @thm:omeas-regularity cũng chạy được.

## Đếm các hình vuông

Cắt mặt phẳng thành các hình vuông cạnh $2^{-k}$. Các hình vuông nằm trong $E$ cho một cận dưới của $m(E)$, và các hình vuông giao $E$ cho một cận trên. @fig:omeas-dyadic-disc làm điều này cho hình tròn đơn vị.

::: figure fig:omeas-dyadic-disc {fig=n6-omeas-dyadic-disc width=0.95}
Hình tròn đơn vị trên các lưới hình vuông cạnh $\frac12$, $\frac14$ và $\frac18$. Các hình vuông đậm nằm trong hình tròn; các hình vuông nhạt giao hình tròn nhưng không nằm trong nó. Diện tích phần đậm và tổng diện tích chặn $\pi$ từ dưới và từ trên.
:::

::: algorithm alg:omeas-dyadic (Đếm dyadic trong và ngoài)
1. cho một tập đóng $E$ trong một hộp $R$ có các đỉnh nằm trên lưới cạnh $h = 2^{-k}$
2. đặt $a = 0$ và $A = 0$
3. với mỗi hình vuông đóng $Q$ cạnh $h$ trong lưới của $R$
4. | nếu $Q \subseteq E$, đặt $a = a + 1$
5. | nếu $Q \cap E \ne \varnothing$, đặt $A = A + 1$
6. trả về $a h^2$ và $A h^2$
:::

Các bước 3 đến 5 là những dòng sau. Tập trả lời bước 4 và 5 qua các phương thức `Contains` và `Meets`.

```go file=examples/N6/outer/outer.go region=dyadic
for i := 0; i < nx; i++ {
    for j := 0; j < ny; j++ {
        q := Box{r.X0 + float64(i)*h, r.Y0 + float64(j)*h,
            r.X0 + float64(i+1)*h, r.Y0 + float64(j+1)*h}
        if s.Contains(q) {
            inner++
        }
        if s.Meets(q) {
            outer++
        }
    }
}
```

Các hình vuông chỉ chồng lên nhau dọc theo các cạnh, có độ đo $0$, nên $a h^2 \le m(E) \le A h^2$. Với hình tròn đơn vị, chương trình cho các cận sau.

| $k$ | diện tích trong | diện tích ngoài | khoảng cách |
|---|---|---|---|
| 1 | 1 | 4 | 3 |
| 5 | 3.007812 | 3.253906 | 0.246094 |
| 10 | 3.137589 | 3.145397 | 0.007809 |

Khoảng cách giảm một nửa khi $k$ tăng thêm một: khoảng $8 \cdot 2^k$ hình vuông diện tích $4^{-k}$ giao đường tròn.

## Thể tích Jordan

N2 gán cho một tập đo được Jordan $D$, tức là một tập có biên có thể tích không (@def:jordan-measurable), thể tích $v(D) = \int 1_D$. Tổng Riemann dưới và trên của $1_D$ trên một lưới chính là diện tích trong và diện tích ngoài của @alg:omeas-dyadic.

::: proposition prop:omeas-jordan
Mọi tập đo được Jordan $D \subseteq \mathbb{R}^n$ đều đo được Lebesgue, và $m(D) = v(D)$.
:::

::: proof
Biên $\partial D$ có thể tích không, nên với mọi $\varepsilon > 0$ nó được phủ bởi hữu hạn hộp có tổng thể tích nhỏ hơn $\varepsilon$. Vậy $m^*(\partial D) = 0$. Phần trong của $D$ là tập mở, nên là tập Borel. Vì $D$ là hợp của phần trong của nó và tập $D \cap \partial D$ có độ đo ngoài $0$, nó đo được.

Với lưới cạnh $2^{-k}$, diện tích trong $a_k$ và diện tích ngoài $A_k$ thỏa $a_k \le m(D) \le A_k$, như ở trên. Chúng là tổng dưới và tổng trên của $1_D$ với lưới đó. Vì $1_D$ khả tích Riemann (N2, @thm:mult-integrable-content-zero), cả hai tổng tiến tới $\int 1_D = v(D)$ khi $k \to \infty$. Vậy $m(D) = v(D)$.
:::

Chiều ngược lại sai. Cho $S$ là tập Cantor béo và $E = S \times [0, 1]$. Các tập $S_k \times [0, 1]$ có diện tích $\frac12 + 2^{-k-1}$ và giảm tới $E$, nên $m(E) = \frac12$. Nhưng không có hình vuông nào nằm trong $E$, nên mọi số đếm trong đều bằng $0$, trong khi các số đếm ngoài tiến tới $\frac12$ (@exr:omeas-dyadic-counts). Vậy $E$ không đo được Jordan, dù nó có độ đo Lebesgue.

## Phép tịnh tiến và phép co giãn

::: proposition prop:omeas-dilation
Cho $E \subseteq \mathbb{R}^n$ đo được Lebesgue, $x \in \mathbb{R}^n$ và $r \ne 0$. Khi đó $E + x$ và $rE$ đo được Lebesgue, với
$$ m(E + x) = m(E), \qquad m(rE) = |r|^n \, m(E). $$ {#eq:omeas-dilation}
:::

@fig:omeas-dilation minh họa thừa số $|r|^n$ cho một chữ L gồm ba hình vuông đơn vị và $r = 2$.

::: figure fig:omeas-dilation {fig=n6-omeas-dilation width=0.75}
Trái: một tập $E$ gồm ba hình vuông đơn vị. Phải: tập $2E$. Mỗi hình vuông đơn vị của $E$ trở thành một hình vuông cạnh $2$, gồm bốn hình vuông đơn vị (một hình được viền), nên $m(2E) = 4 \cdot 3 = 12$.
:::

::: proof
Ánh xạ $\phi(y) = ry + x$ biến một hộp $B$ thành một hộp có mọi cạnh nhân với $|r|$, nên $|\phi(B)| = |r|^n |B|$. Các phủ của $E$ bằng hộp mở chuyển thành các phủ của $\phi(E)$ và ngược lại, nên $m^*(\phi(S)) = |r|^n m^*(S)$ với mọi tập $S$. Chứng minh của @prop:omeas-translate-line khi đó chỉ ra rằng $\phi(E)$ qua phép thử.
:::

Chương 11 chứng minh quy tắc tổng quát $m(T(E)) = |\det T| \, m(E)$ với một ánh xạ tuyến tính $T$, và @eq:omeas-dilation là trường hợp $T = r I$.

## Chỉ có một độ đo bất biến

Chứng minh lại đếm các khối lập phương. Các khối lập phương dyadic cấp $k$ là các hộp $\prod_i (j_i 2^{-k}, (j_i + 1) 2^{-k}]$ với các số nguyên $j_i$. Chúng là tịnh tiến của nhau, và $2^{nk}$ khối trong số đó ghép thành $(0, 1]^n$.

::: theorem thm:omeas-translation-unique (Tính duy nhất của độ đo Lebesgue)
Cho $\mu$ là một độ đo trên các tập Borel của $\mathbb{R}^n$ với $\mu(E + x) = \mu(E)$ với mọi tập Borel $E$ và mọi $x \in \mathbb{R}^n$, và với $c = \mu((0, 1]^n) < \infty$. Khi đó $\mu = c \, m$ trên các tập Borel. Đặc biệt, độ đo Lebesgue là độ đo Borel bất biến tịnh tiến duy nhất gán cho $(0, 1]^n$ độ đo $1$.
:::

::: proof
Một khối lập phương dyadic $P$ cấp $k$ có $2^{nk}$ tịnh tiến ghép thành $(0, 1]^n$, nên $2^{nk} \mu(P) = c$ và $\mu(P) = c \, 2^{-nk} = c \, m(P)$. Mọi tập bị chặn nằm trong hữu hạn tịnh tiến của $(0, 1]^n$, nên $\mu$ hữu hạn trên các tập bị chặn.

Cho $B = \prod_i (a_i, b_i]$ là một hộp nửa mở bị chặn. Gọi $D_k$ là hợp của các khối lập phương dyadic cấp $k$ nằm trong $B$, và $D_k'$ là hợp của các khối giao $B$. Khi đó $D_k \subseteq B \subseteq D_k'$, và cả hai đều là hợp rời hữu hạn của các khối lập phương, trên đó $\mu = c \, m$. Do đó
$$ c \, m(D_k) \le \mu(B) \le c \, m(D_k'). $$
Vì $D_k \supseteq \prod_i (a_i + 2^{-k}, b_i - 2^{-k}]$ và $D_k' \subseteq \prod_i (a_i - 2^{-k}, b_i + 2^{-k}]$ khi $2^{-k}$ đủ nhỏ, cả hai cận đều tiến tới $c \, m(B)$. Vậy $\mu(B) = c \, m(B)$.

Gọi $\mathcal{A}_n$ là họ các hợp rời hữu hạn của các hộp $\prod_i (a_i, b_i]$ với $-\infty \le a_i < b_i \le \infty$. Như trên đường thẳng, đây là một đại số tập hợp sinh ra các tập Borel, và $m$ trên $\mathcal{A}_n$ là một tiền độ đo $\sigma$-hữu hạn. Một hộp không bị chặn là hợp tăng của các hộp bị chặn, nên theo tính liên tục từ dưới, $\mu = c \, m$ trên $\mathcal{A}_n$. Cả $\mu$ và $c \, m$ đều là các độ đo trên các tập Borel mở rộng tiền độ đo $\sigma$-hữu hạn $c \, m$ trên $\mathcal{A}_n$, nên chúng bằng nhau theo @thm:omeas-extension.
:::

Điều kiện $c < \infty$ là cần thiết. Độ đo gán cho mọi tập Borel khác rỗng độ đo $\infty$ là bất biến tịnh tiến, độ đo đếm cũng vậy; không độ đo nào trong hai độ đo đó là bội của $m$.

::: check chk:omeas-rn
1. Tìm $m_2$ của tam giác có các đỉnh $(0, 0)$, $(1, 0)$, $(0, 1)$ bằng @prop:omeas-jordan, và giải thích vì sao cạnh huyền có độ đo $0$.
2. Trong @fig:omeas-dyadic-disc với $k = 1$, vì sao cả $16$ hình vuông đều giao hình tròn?
3. Cho $E \subseteq \mathbb{R}^3$ đo được với $m(E) = 5$. Tìm $m(-2E + (1, 1, 1))$.
:::
