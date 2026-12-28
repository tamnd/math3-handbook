---
title: "Nhóm afin và nhóm hầu đơn"
source: content/A15-finite-group-theory/10-onan-scott/04-onan-affine.md
source_hash: "ea32901b"
translator: agent
reviewed_by: ""
---

Hai loại nhóm nguyên thủy đầu tiên là các nhóm có đế abel hoặc đế đơn. Chương 1 đã xét đầy đủ loại thứ nhất.

## Kiểu afin

Một nhóm nguyên thủy $G$ thuộc *kiểu afin* nếu đế của nó abel. Theo @thm:prim-two-minimal và @thm:prim-affine, đế $V$ khi đó là một nhóm abel sơ cấp chính quy cấp $p^d$. Các điểm là các vectơ của $V$, và $G = V \rtimes G_0$ với một nhóm con bất khả quy $G_0$ của $\mathrm{GL}_d(p)$. Ngược lại, mỗi nhóm con bất khả quy cho một nhóm như thế. Vậy các nhóm nguyên thủy kiểu afin cũng chính là các nhóm tuyến tính bất khả quy trên các trường nguyên tố.

Điều này ăn khớp với @lem:onan-maximal-invariant. Nhóm $V$ chính quy, nên $G$ nguyên thủy khi và chỉ khi $0$ và $V$ là các nhóm con $G_0$-bất biến duy nhất của $V$.

## Kiểu hầu đơn

::: theorem thm:onan-almost-simple (Nhóm nguyên thủy có đế đơn) {lean="none: không có trong Mathlib"}

1. Cho $G \le \operatorname{Sym}(X)$ là nguyên thủy, và cho $T = \operatorname{Soc}(G)$ là một nhóm đơn không abel. Khi đó phép liên hợp cho một đẳng cấu từ $G$ đến một nhóm nằm giữa $\operatorname{Inn}(T)$ và $\operatorname{Aut}(T)$. Vậy $G$ là hầu đơn. Nhóm con ổn định $G_x$ của một điểm là một nhóm con tối đại của $G$ không chứa $T$, và $|X| = |T : T \cap G_x|$.
2. Ngược lại, cho $\operatorname{Inn}(T) \le G \le \operatorname{Aut}(T)$ với một nhóm đơn không abel $T$, và cho $M$ là một nhóm con tối đại của $G$ không chứa $\operatorname{Inn}(T)$. Khi đó tác động của $G$ lên các lớp kề của $M$ là trung thành và nguyên thủy, và đế của nó là $\operatorname{Inn}(T)$.
:::

::: proof
1. Nhóm $T$ chuẩn tắc trong $G$ và không có nhóm con chuẩn tắc thực sự không tầm thường nào, nên nó là một nhóm con chuẩn tắc tối tiểu. Một nhóm thứ hai như thế sẽ nằm trong đế $T$. Vậy $T$ là nhóm duy nhất, và $C_G(T) = 1$ theo @prop:onan-embedding. Do đó $G \to \operatorname{Aut}(T)$ là đơn ánh, và nó biến $T$ thành toàn bộ $\operatorname{Inn}(T)$. Theo @cor:prim-maximal, nhóm $G_x$ tối đại trong $G$. Nhóm $T$ bắc cầu, nên nó không nằm trong $G_x$, và $|X| = |T : T_x|$.
2. Tác động lên $G/M$ là nguyên thủy theo @cor:prim-maximal. Cho $R \ne 1$ là một nhóm con chuẩn tắc của $G$. Nếu $R \cap \operatorname{Inn}(T) = 1$, thì $R$ giao hoán với mọi phần tử của $\operatorname{Inn}(T)$ theo @lem:sdp-commute. Theo @eq:gfit-inner-conjugate, một tự đẳng cấu giao hoán với mọi $c_t$ thỏa mãn $c_{\alpha(t)} = c_t$, nên $\alpha(t) = t$ với mọi $t$. Điều này cho $R = 1$, một mâu thuẫn. Vậy $R \cap \operatorname{Inn}(T) \ne 1$, và $R$ chứa nhóm đơn $\operatorname{Inn}(T)$. Do đó $\operatorname{Inn}(T)$ là nhóm con chuẩn tắc tối tiểu duy nhất, và nó là đế. Hạt nhân của tác động là một nhóm con chuẩn tắc nằm trong $M$. Nó không chứa $\operatorname{Inn}(T)$, nên nó là $1$.
:::

Một nhóm nguyên thủy thuộc *kiểu hầu đơn* nếu đế của nó là một nhóm đơn không abel. Định lý chuyển việc tìm các nhóm này thành việc tìm các nhóm con tối đại của các nhóm hầu đơn. Nó không cho danh sách nào. Chỉ với một nhóm đơn, việc này đã có thể là một công trình dài, và Chương 11 chỉ cho câu trả lời đối với các nhóm con có chỉ số là lũy thừa của một số nguyên tố.

Phần 2 cần giả thiết rằng $M$ không chứa $\operatorname{Inn}(T)$. Nhóm $M = A_5$ tối đại trong $S_5$, nhưng tác động của $S_5$ lên hai lớp kề của nó không trung thành.

Ở đây còn một câu hỏi để ngỏ: $T$ có thể chính quy không, tức là có thể xảy ra $T \cap G_x = 1$ không? Câu trả lời là không. Chứng minh của ta giả sử giả thuyết Schreier đúng, nên rốt cuộc nó dựa vào sự phân loại các nhóm đơn hữu hạn. Xem @prop:onan-inner.

## Các nhóm nguyên thủy bậc 5, 6, 7 và 8

::: example ex:onan-small (Các bậc từ 5 đến 8)
Bảng sau có mọi nhóm nguyên thủy thuộc các bậc này, sai khác một đẳng cấu hoán vị. Các số 5, 4, 7 và 7 phù hợp với [@oeisa000019].

| Bậc | Kiểu afin | Kiểu hầu đơn |
| --- | --- | --- |
| 5 | $\mathbb{Z}/5$, $D_5$, $\mathrm{AGL}_1(5)$ | $A_5$, $S_5$ |
| 6 | không có | $\mathrm{PSL}_2(5)$, $\mathrm{PGL}_2(5)$, $A_6$, $S_6$ |
| 7 | $\mathbb{Z}/7$, $D_7$, $7{:}3$, $\mathrm{AGL}_1(7)$ | $\mathrm{PSL}_3(2)$, $A_7$, $S_7$ |
| 8 | $\mathrm{AGL}_1(8)$, $\mathrm{A\Gamma L}_1(8)$, $\mathrm{AGL}_3(2)$ | $\mathrm{PSL}_2(7)$, $\mathrm{PGL}_2(7)$, $A_8$, $S_8$ |

Ở đây $7{:}3$ là nhóm các ánh xạ $x \mapsto ax + b$ của $\mathbb{F}_7$ với $a \in \{1, 2, 4\}$. Nhóm $\mathrm{A\Gamma L}_1(8)$ có các ánh xạ $x \mapsto ax^{2^i} + b$ của $\mathbb{F}_8$ với $a \ne 0$, nên cấp của nó là $8 \cdot 7 \cdot 3 = 168$. Hai nhóm $\mathrm{PSL}_2(5)$ và $\mathrm{PSL}_2(7)$ tác động lên các điểm của một đường thẳng xạ ảnh, nhóm thứ nhất trên 6 điểm và nhóm thứ hai trên 8 điểm. Nhóm $\mathrm{PSL}_3(2)$ tác động lên 7 vectơ khác không của $\mathbb{F}_2^3$.

Với bậc nguyên tố $p$, các nhóm afin dễ tìm bằng tay. Đó là các nhóm $V \rtimes H$ với $H \le \mathrm{GL}_1(p)$, một nhóm cho mỗi ước của $p - 1$. Điều này cho ba nhóm với $p = 5$ và bốn nhóm với $p = 7$. Với bậc 8, ta cần các nhóm con bất khả quy của $\mathrm{GL}_3(2)$, một nhóm cấp 168. Chúng có các cấp 7, 21 và 168. Với bậc 6, không có nhóm afin nào, vì 6 không phải là lũy thừa của một số nguyên tố.

Chương trình `Small` viết ra các phần tử sinh của những nhóm này, và `TestSmall` kiểm tra rằng mỗi nhóm là nguyên thủy và tìm kiểu của nó. Với $n \le 7$, phép kiểm thử `TestPairs` còn xét mọi cặp hoán vị. Cấp của các nhóm nguyên thủy mà nó tìm thấy đúng là các cấp trong bảng.
:::

Cấp và bậc không xác định kiểu. Cả hai nhóm $\mathrm{A\Gamma L}_1(8)$ và $\mathrm{PSL}_2(7)$ đều có bậc 8 và cấp 168. Một nhóm giải được, còn nhóm kia là nhóm đơn.

## Hai nhóm con chuẩn tắc tối tiểu

Trường hợp 3 của @thm:prim-two-minimal có một đế gồm hai phần. Mệnh đề tiếp theo tìm nhóm con ổn định $N_x$ trong trường hợp này.

::: proposition prop:onan-two-minimal (Hai nhóm con chuẩn tắc tối tiểu) {lean="none: không có trong Mathlib"}
Cho $G$ là nguyên thủy với hai nhóm con chuẩn tắc tối tiểu $M$ và $C$, và cho $N = \operatorname{Soc}(G) = M \times C$. Khi đó
$$
N_x = \{(u, \theta(u)) : u \in M\}
$$ {#eq:onan-graph}
với một đẳng cấu $\theta \colon M \to C$. Nếu $M = T_1 \times \dots \times T_m$ với các nhân tử đơn, thì $C = \theta(T_1) \times \dots \times \theta(T_m)$, và $N_x$ là tích của các nhóm con chéo đầy đủ của $T_i \times \theta(T_i)$ với $i = 1, \dots, m$. Nhóm $G$ hoán vị bắc cầu $m$ cặp $\{T_i, \theta(T_i)\}$.
:::

::: proof
Theo @thm:prim-two-minimal, cả $M$ và $C$ đều chính quy. Vậy $|N_x| = |N|/|X| = |M|$. Hạt nhân của phép chiếu $N_x \to M$ là $N_x \cap C = C_x = 1$, và khi so sánh các cấp, ta thấy $N_x \to M$ là một đẳng cấu. Tương tự, $N_x \to C$ cũng là một đẳng cấu. Vậy $N_x$ là đồ thị của một đẳng cấu $\theta$. Các nhóm con chuẩn tắc đơn của $C$ là ảnh của các nhóm con chuẩn tắc đơn của $M$, và đồ thị đó tách thành các đồ thị của các ánh xạ $T_i \to \theta(T_i)$.

Các đồ thị này là các khối của $N_x$ trong @lem:onan-scott. Phân hoạch thành các khối là duy nhất, nên $G_x$ hoán vị các khối. Vì $G$ hoán vị bắc cầu $T_1, \dots, T_m$, @lem:onan-maximal-invariant cho thấy $G_x$ cũng vậy. Vậy $G_x$ bắc cầu trên các cặp. Một phần tử của $N$ biến mỗi nhân tử thành chính nó, và $G = NG_x$.
:::

Với $m = 1$, ta có $N \cong T^2$, và $N_x$ là một nhóm con chéo đầy đủ. Ví dụ $A_5 \times A_5$ trên 60 điểm thuộc loại này. Những nhóm như thế thuộc kiểu đường chéo của mục tiếp theo. Với $m \ge 2$, nhóm thuộc kiểu tích, như chứng minh của @thm:onan-scott cho thấy.

::: check chk:onan-affine
1. Có bao nhiêu nhóm nguyên thủy kiểu afin có bậc 13? Còn bậc 4?
2. Nhóm con tối đại nào của $S_5$ cho một tác động nguyên thủy bậc 10?
3. Nhóm $A_5$ có các nhóm con tối đại thuộc các cấp 12, 10 và 6. Các tác động nguyên thủy của nó có các bậc nào?
:::
