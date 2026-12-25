---
title: "Biểu diễn và đặc trưng"
source: content/G12-lie-groups/06-representations-su2/02-sutw-representations.md
source_hash: "3054fb76"
translator: agent
reviewed_by: ""
---

Trong chương này, $dg$ là độ đo Haar của một nhóm compact $G$ với tổng khối lượng $1$ (@thm:lhaa-haar). Các không gian vectơ là phức nếu ta không nói gì khác, và một tích vô hướng tuyến tính ở vị trí thứ hai.

::: definition def:sutw-representation (Biểu diễn liên tục)
Cho $G$ là một nhóm Lie và $V$ là một không gian vectơ thực hoặc phức có số chiều hữu hạn. Một **biểu diễn liên tục** của $G$ trên $V$ là một đồng cấu liên tục từ $G$ vào $GL(V)$. Ta viết $gv$ cho ảnh của $v \in V$ qua $g \in G$.

Nếu $V$ là một không gian Hilbert có số chiều vô hạn thì mỗi $g$ phải tác động bởi một ánh xạ tuyến tính bị chặn, với $(gh)v = g(hv)$ và $ev = v$. Ánh xạ $g \mapsto gv$ từ $G$ vào $V$ phải liên tục với mỗi $v \in V$.
:::

::: lean def:sutw-representation
:::

Trong số chiều hữu hạn, điều kiện với mỗi $v$ giống như điều kiện đầu: áp dụng nó cho các vectơ của một cơ sở. Trong chương này, mỗi biểu diễn có số chiều hữu hạn, trừ các không gian hàm trong các Mục 6.6 và 6.7.

Một ánh xạ tuyến tính $A \colon V \to W$ giữa hai biểu diễn là một [$G$-ánh xạ]{.idx} nếu $A(gv) = g(Av)$ với mọi $g$ và $v$. Các biểu diễn đẳng cấu nếu có một $G$-ánh xạ song ánh. Không gian con bất biến và biểu diễn bất khả quy được định nghĩa trong @sec:lhaa-averaging. Nếu $G$ compact thì $V$ có một tích vô hướng bất biến (@thm:lhaa-averaging), và $V$ là một tổng trực tiếp của các biểu diễn bất khả quy (@cor:lhaa-complete-reducibility).

Từ $V$ và $W$ ta tạo ra các biểu diễn mới. Trên $V \oplus W$, nhóm tác động trong cả hai phần. Trên [[tensor-product|tích tensor]] và trên [[dual-space|không gian đối ngẫu]], nó tác động bởi $g(v \otimes w) = gv \otimes gw$ và $(g\varphi)(v) = \varphi(g^{-1}v)$, và trên các ánh xạ tuyến tính $A \colon V \to W$ bởi $gAg^{-1}$. Nghịch đảo làm cho quy tắc thứ hai là một đồng cấu. [[symmetric-power|Lũy thừa đối xứng]] $\operatorname{Sym}^2 V$ và [[exterior-power|lũy thừa ngoài]] $\Lambda^2 V$ là ảnh của hai phép chiếu $\frac12(1 \pm s)$ của $V \otimes V$, ở đó $s(v \otimes w) = w \otimes v$. Tương tự, $\operatorname{Sym}^n V$ là phần của $V^{\otimes n}$ mà mọi hoán vị giữ cố định. Vì $s$ là một $G$-ánh xạ, $V \otimes V = \operatorname{Sym}^2 V \oplus \Lambda^2 V$ như các biểu diễn.

::: proposition prop:sutw-schur (Bổ đề Schur)
Cho $V$ và $W$ là các biểu diễn phức bất khả quy của $G$ có số chiều hữu hạn.

1. Một $G$-ánh xạ $A \colon V \to W$ bằng $0$ hoặc là song ánh.
2. Một $G$-ánh xạ $A \colon V \to V$ là $c \cdot 1$ với một số $c \in \mathbb{C}$.
:::

::: proof
Hạt nhân và ảnh của $A$ bất biến. Nếu $A \ne 0$ thì hạt nhân là $0$ và ảnh là $W$. Trong phần 2, cho $c$ là một trị riêng của $A$. Khi đó $A - c \cdot 1$ là một $G$-ánh xạ không phải là song ánh, nên nó bằng $0$ theo phần 1.
:::

::: lean prop:sutw-schur
:::

Đây là [[schur-lemma|bổ đề Schur]] cho các nhóm. Nếu $V = V_1 \oplus \dots \oplus V_r$ với các $V_i$ bất khả quy, và $W$ bất khả quy, thì các $G$-ánh xạ $W \to V$ tạo thành một không gian có số chiều bằng số các $V_i$ đẳng cấu với $W$. Vậy số này chỉ phụ thuộc vào $V$. Ta gọi nó là bội của $W$ trong $V$.

::: lemma lem:sutw-orthogonal (Các phần trực giao) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $U$ và $W$ là các không gian con bất khả quy của một biểu diễn $V$ có một tích vô hướng bất biến, ở đó $V$ có thể là một không gian Hilbert và $U$, $W$ có số chiều hữu hạn. Nếu $U$ và $W$ không đẳng cấu thì $U \perp W$.
:::

::: proof
Phép chiếu trực giao lên $W$ là một $G$-ánh xạ, vì $W$ và $W^\perp$ bất biến. Thu hẹp $U \to W$ của nó bằng $0$ theo @prop:sutw-schur.
:::

::: definition def:sutw-character (Đặc trưng)
Cho $V$ là một biểu diễn liên tục phức của $G$ có số chiều hữu hạn. **Đặc trưng của biểu diễn liên tục** $V$ là hàm $\chi_V \colon G \to \mathbb{C}$ mà $\chi_V(g)$ là vết của $g$ trên $V$.
:::

::: lean def:sutw-character
:::

Đặc trưng liên tục, $\chi_V(e) = \dim V$, và $\chi_V(hgh^{-1}) = \chi_V(g)$. Một hàm có tính chất cuối được gọi là một [hàm lớp]{.idx}. Các biểu diễn đẳng cấu có cùng đặc trưng. Từ vết của các ma trận khối ta được
$$ \chi_{V \oplus W} = \chi_V + \chi_W , \qquad \chi_{V \otimes W} = \chi_V\chi_W , \qquad \chi_{V^*}(g) = \chi_V(g^{-1}) . $$ {#eq:sutw-character-rules}

Cho $G$ compact. Trong một cơ sở trực chuẩn đối với một tích vô hướng bất biến, mỗi $g$ là một ma trận unita, nên nó chéo hóa được, với các trị riêng $\lambda_1, \dots, \lambda_n$ có giá trị tuyệt đối $1$. Vậy $\chi_{V^*} = \overline{\chi_V}$. Các trị riêng của $g$ là $\lambda_i\lambda_j$ với $i \le j$ trên $\operatorname{Sym}^2 V$, và với $i < j$ trên $\Lambda^2 V$. Do đó
$$ \chi_{\operatorname{Sym}^2 V}(g) = \tfrac12\big( \chi_V(g)^2 + \chi_V(g^2) \big) , \qquad \chi_{\Lambda^2 V}(g) = \tfrac12\big( \chi_V(g)^2 - \chi_V(g^2) \big) . $$ {#eq:sutw-squares}

::: example ex:sutw-circle (Đường tròn)
Cho $G = U(1)$ là nhóm đường tròn. Nếu $V$ bất khả quy thì chính mỗi $g$ là một $G$-ánh xạ, vì $G$ giao hoán. Vậy $g$ tác động bởi một vô hướng, và $\dim V = 1$. Các đồng cấu liên tục $U(1) \to \mathbb{C}^\times$ là $e^{it} \mapsto e^{ikt}$ với $k \in \mathbb{Z}$: một nhóm một tham số $t \mapsto e^{ct}$ có chu kỳ $2\pi$ đúng khi $c \in i\mathbb{Z}$.
:::

::: pitfall pit:sutw-real (Không gian thực)
Phần 2 của @prop:sutw-schur sai với các không gian vectơ thực. Các phép xoay của mặt phẳng tác động lên $\mathbb{R}^2$, và biểu diễn này bất khả quy. Nhưng mỗi phép xoay giao hoán với mọi phép xoay khác. Trên [[complexification|phức hóa]] $\mathbb{C}^2$, chúng có các vectơ riêng chung $(1, \pm i)$, nên $\mathbb{C}^2$ tách.
:::

::: check chk:sutw-representations
1. Cho $SO(3)$ tác động lên $V = \mathbb{C}^3$. $\chi_V$ tại phép xoay góc $\theta$ là gì, và $\chi_{V \otimes V}$ là gì?
2. Chứng minh rằng $A \mapsto gAg^{-1}$ trên các ánh xạ tuyến tính $V \to W$ đẳng cấu với $V^* \otimes W$.
3. Cho $V$ bất khả quy. Có bao nhiêu $G$-ánh xạ $V \oplus V \to V \oplus V$: số chiều của không gian đó là bao nhiêu?
:::
