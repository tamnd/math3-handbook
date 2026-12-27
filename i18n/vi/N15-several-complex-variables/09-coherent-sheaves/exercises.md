---
title: "Bài tập"
source: content/N15-several-complex-variables/09-coherent-sheaves/exercises.md
source_hash: "24285a98"
translator: agent
reviewed_by: ""
---

::: exercise exr:ochr-powers-of-z {level=1}
Tìm một quan hệ sinh ra bó $\mathcal{R}(z, z^2)$ trên $\mathbb{C}$. Sau đó tìm một quan hệ sinh ra $\mathcal{R}(z^2 - z, z^2 - 1)$.
:::

::: exercise exr:ochr-four-sheaves {level=1}
Trong các bó $\mathcal{O}$-môđun trên $\mathbb{C}$ sau đây, những bó nào có kiểu hữu hạn?

1. Bó có thớ $\mathbb{C}$ tại $0$ và thớ $0$ tại các điểm khác, trong đó $f$ tác động bằng phép nhân với $f(0)$.
2. Bó các hàm phân hình chỉ có cực điểm tại $0$, với cấp nhiều nhất là 2.
3. Bó các hàm phân hình chỉ có cực điểm tại $0$, với cấp bất kỳ.
4. Bó các hàm chỉnh hình $f$ với $f(\frac1m) = 0$ với mọi số nguyên $m \ge 1$ mà $\frac1m$ thuộc miền xác định của $f$.
:::

::: exercise exr:ochr-line-and-point {level=1}
Cho $\mathcal{F} = \mathcal{O}/(z^2, zw)$ trên $\mathbb{C}^2$. Tìm giá của $\mathcal{F}$, các số $\dim \mathcal{F}(x)$, linh hóa tử, và các điểm mà tại đó $\mathcal{F}$ tự do địa phương.
:::

::: exercise exr:ochr-row {level=1}
Tìm $\dim \mathcal{F}(x)$ tại mọi điểm của $\mathbb{C}^2$ đối với đối hạt nhân của hàng $(z, w) : \mathcal{O}^2 \to \mathcal{O}$, và đối với đối hạt nhân của cột có các phần tử $z$ và $w$. Chỉ ra rằng bó thứ hai đẳng cấu với một bó iđêan.
:::

::: exercise exr:ochr-one-variable {level=2}
Cho $\mathcal{F}$ là một bó mạch lạc trên một tập mở trong $\mathbb{C}$. Chỉ ra rằng ở gần mỗi điểm $a$, bó này đẳng cấu với một tổng $\mathcal{O}^r \oplus \mathcal{O}/((z - a)^{m_1}) \oplus \dots \oplus \mathcal{O}/((z - a)^{m_s})$.
:::

::: exercise exr:ochr-agree {level=2}
Cho $\mathcal{F}$ và $\mathcal{G}$ là các bó con mạch lạc của một bó mạch lạc trên $X$. Chỉ ra rằng $\{x \in X : \mathcal{F}_x \ne \mathcal{G}_x\}$ là một tập giải tích. Nói riêng, nếu $\mathcal{F}$ và $\mathcal{G}$ trùng nhau tại $a$, thì chúng trùng nhau ở gần $a$.
:::

::: exercise exr:ochr-real-line {level=2}
Xét bó các hàm chỉnh hình trên các tập mở của $\mathbb{C}$ bằng $0$ tại các điểm thực. Tìm các thớ của bó này. Bó này có mạch lạc không? Vì sao điều này không mâu thuẫn với @thm:ochr-cartan?
:::

::: exercise exr:ochr-dual {level=2}
Cho $\mathcal{I} \subseteq \mathcal{O}$ là bó iđêan của gốc tọa độ trong $\mathbb{C}^2$. Chỉ ra rằng mỗi đồng cấu $\mathcal{I} \to \mathcal{O}$ là phép nhân với một hàm, nên $\mathcal{H}om(\mathcal{I}, \mathcal{O}) \cong \mathcal{O}$. Đối với gốc tọa độ trong $\mathbb{C}$, điều gì khác đi?
:::

::: exercise exr:ochr-closed-bidisc {level=2}
Với một tập compact $K$, gọi $\mathcal{O}(K)$ là vành các hàm chỉnh hình ở gần $K$, tức là trên một lân cận nào đó của $K$. Hai hàm như vậy được coi là bằng nhau nếu chúng trùng nhau ở gần $K$, tức là trên một lân cận đủ nhỏ của $K$.

1. Chỉ ra rằng $\mathcal{O}(\bar D)$ là một miền iđêan chính với mỗi đĩa đóng $\bar D \subseteq \mathbb{C}$.
2. Cho $f_1, \dots, f_q$ là các hàm chỉnh hình ở gần $0 \in \mathbb{C}^2$. Chỉ ra rằng có các song đĩa đóng $K$ có tâm $0$, nhỏ tùy ý, sao cho môđun gồm mọi quan hệ $a \in \mathcal{O}(K)^q$ của các $f_i$ là hữu hạn sinh. Không dùng Chương 10.
:::

::: exercise exr:ochr-torsion {level=2}
Cho $\mathcal{F}$ là một bó mạch lạc trên $X$. *Phần xoắn* $\mathcal{T}(\mathcal{F})$ gồm các lát cắt $s$ sao cho với mỗi $x$, có một $h \in \mathcal{O}_x$ với $h \ne 0$ và $hs_x = 0$. Chỉ ra rằng $\mathcal{T}(\mathcal{F})$ là hạt nhân của đồng cấu từ $\mathcal{F}$ vào $\mathcal{H}om(\mathcal{H}om(\mathcal{F}, \mathcal{O}), \mathcal{O})$ biến $s$ thành $\varphi \mapsto \varphi(s)$. Vậy nó mạch lạc.
:::

::: exercise exr:ochr-no-zeros {level=2}
Cho $f_1, \dots, f_m \in \mathcal{O}(X)$ là các hàm không có không điểm chung.

1. Chỉ ra rằng chúng sinh ra $\mathcal{O}_X$.
2. Có phải luôn có các $g_i \in \mathcal{O}(X)$ với $\sum_i g_if_i = 1$ không? Xét $z$ và $w$ trên $\mathbb{C}^2 \setminus \{0\}$.
:::

::: exercise exr:ochr-double-line {level=2}
Cho $L$ là mô hình địa phương của bó iđêan $(z^2)$ trên $\mathbb{C}^2$, gọi là một *đường thẳng kép*.

1. Chỉ ra rằng mỗi mầm trong $\mathcal{O}_{L, 0}$ là $g(w) + z \, h(w)$ với đúng một cặp $g, h \in \mathcal{O}_1$, và viết tích của hai mầm như vậy.
2. Cho $F : L \to \mathbb{C}$ được cho bởi $w$. Tìm $F_\ast\mathcal{O}_L$ và $\nu$.
3. Với những $g, h$ nào thì hàm $g(w) + z \, h(w)$ trên $L$ có giá trị $0$ tại mỗi điểm?
:::

::: exercise exr:ochr-fiber-program {level=2 compute=true}
Cho $I \subseteq \mathcal{O}_n$ là một iđêan, và đặt $c_N = \dim_{\mathbb{C}} \mathcal{O}_n/(I + \mathfrak{m}_n^N)$.

1. Chỉ ra rằng từ $c_N = c_{N + 1}$ suy ra $\dim_{\mathbb{C}} \mathcal{O}_n/I = c_N$.
2. Viết một chương trình tìm $c_N$ bằng đại số tuyến tính cho các đa thức có hệ số hữu tỉ.
3. Tìm $\nu(0)$ đối với các ánh xạ $(z^2, w^2)$, $(z^2 - w, w^2 - z)$ và $(z^2 - w^3, zw)$ từ $\mathbb{C}^2$ vào $\mathbb{C}^2$, và $\nu(-\frac14, -\frac14)$ đối với ánh xạ thứ hai.
:::

::: exercise exr:ochr-maximal-powers {level=2}
Cho $m \ge 1$ và $I = (z^m, z^{m - 1}w, \dots, w^m) \subseteq \mathcal{O}_2$. Tìm một giải thức tự do của $\mathcal{O}_2/I$ và các số $p_i$ của @thm:ochr-syzygies.
:::

::: exercise exr:ochr-real-umbrella {level=3}
Cho $\mathcal{A}$ là bó các hàm giải tích thực trên $\mathbb{R}^3$, và $f = x^2 - y^2z$. Cho $\mathcal{J} \subseteq \mathcal{A}$ là bó các hàm bằng $0$ trên cái ô thực $A = \{f = 0\}$ trong @fig:ochr-real.

1. Chỉ ra rằng $\mathcal{J}_0 = (f)$. *Gợi ý:* các điểm $(sy, y, s^2)$ thuộc $A$.
2. Tìm $\mathcal{J}_a$ với $a = (0, 0, c)$ và $c < 0$.
3. Chỉ ra rằng $\mathcal{J}$ không có kiểu hữu hạn.
:::

::: figure fig:ochr-real {fig=n15-ochr-real width=0.6}
Cái ô thực $x^2 = y^2z$. Với $z < 0$, chỉ có trục $z$ thuộc cái ô này, với các điểm như $a$.
:::

::: exercise exr:ochr-normalization {level=3}
Cho $A = \{w^2 = z^3\} \subseteq \mathbb{C}^2$ và $F : \mathbb{C} \to A$, $F(t) = (t^2, t^3)$. Xem $F_\ast\mathcal{O}_{\mathbb{C}}$ là một bó trên $\mathbb{C}^2$.

1. Chỉ ra rằng $F$ hữu hạn, và $F_\ast\mathcal{O}_{\mathbb{C}}$ là đối hạt nhân của ma trận $M$ trong @eq:ochr-cusp-matrix.
2. Chỉ ra rằng đối hạt nhân của $\mathcal{O}_A \to F_\ast\mathcal{O}_{\mathbb{C}}$ có thớ $\mathbb{C}$ tại $0$ và thớ $0$ tại các điểm khác.
:::

::: exercise exr:ochr-noetherian {level=4}
Cho $K = \{|z_1| \le r_1, \, |z_2| \le r_2\} \subseteq \mathbb{C}^2$, và cho $R = \mathcal{O}(K)$ như trong @exr:ochr-closed-bidisc. Chỉ ra rằng vành $R$ là vành Noether. Bạn có thể dùng một kết quả của Chương 10. *Cho các lát cắt $s_1, \dots, s_m$ của một bó mạch lạc trên một lân cận của $K$ sinh ra bó này tại mọi điểm của $K$. Khi đó, trên một lân cận đủ nhỏ của $K$, mỗi lát cắt được xác định ở gần $K$ đều có dạng $\sum_i c_is_i$ với $c_i \in R$.* Các bước sau đây do ta tự đặt ra.

1. Cho $I_1 \subseteq I_2 \subseteq \dots$ là các iđêan hữu hạn sinh của $R$. Chỉ cần tìm $k_0$ với $I_k\mathcal{O}_x = I_{k_0}\mathcal{O}_x$ với mọi $k \ge k_0$ và mọi $x \in K$.
2. Cho $0 \ne f \in I_1$ và $A = \{f = 0\}$. Khi đó $E = K \cap \operatorname{Sing} A$ hữu hạn, và $(A \cap K) \setminus E$ chỉ có hữu hạn thành phần liên thông. *Gợi ý:* trên một nhánh của $A$ với tham số $t$, xét các cung $|z_i(t)| = r_i$.
3. Tại $x \in (A \cap K) \setminus E$, cho $t = 0$ là một phương trình rút gọn của $A$. Khi đó $I_k\mathcal{O}_x = t^{m_k(x)}\mathfrak{a}$, trong đó $\mathfrak{a}$ là $\mathcal{O}_x$ hoặc có đối chiều hữu hạn. Số $m_k(x)$ là hằng trên mỗi thành phần liên thông.
4. Với $k$ lớn, các iđêan $I_k\mathcal{O}_x$ không đổi tại mọi điểm của $K$, trừ hữu hạn điểm.
:::

::: exercise exr:ochr-lean {level=2 lean=true}
Cho $R$ là một vành giao hoán. Một môđun $M$ trên $R$ là *mạch lạc* nếu nó hữu hạn sinh và nếu hạt nhân của mỗi ánh xạ tuyến tính $R^n \to M$ hữu hạn sinh. Chứng minh trong Lean rằng hạt nhân của một ánh xạ tuyến tính giữa các môđun mạch lạc là mạch lạc. Đây là phần nào của @thm:ochr-serre?
:::

## Cùng trao đổi

- **Giảng cho một bạn cùng lớp.** Giải thích sự khác nhau giữa “hữu hạn sinh tại mỗi điểm” và “hữu hạn sinh ở gần mỗi điểm”. Dùng hai phần của @fig:ochr-relations.
- **Thảo luận.** Thớ của $z \mapsto z^2$ trên $0$ là một điểm được tính hai lần. Trong công việc của bạn, ở đâu bạn đếm các nghiệm kể cả bội, và điều gì sẽ sai nếu không tính bội?
- **Dự án.** Mở rộng chương trình của chương này sang các môđun trên $\mathbb{Q}[z_1, z_2, z_3]$ được cho bởi một ma trận, và tính các số $p_i$ đối với các iđêan của ba hoặc bốn điểm trong mặt phẳng.
