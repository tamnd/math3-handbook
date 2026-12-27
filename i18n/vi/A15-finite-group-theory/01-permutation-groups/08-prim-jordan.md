---
title: "Các định lý Jordan"
source: content/A15-finite-group-theory/01-permutation-groups/08-prim-jordan.md
source_hash: "cbc3f8d5"
translator: agent
reviewed_by: ""
---

Giả sử bạn biết một phần tử của một nhóm nguyên thủy, và phần tử đó di chuyển ít điểm. Vào thập niên 1870, Jordan chứng minh rằng điều này nói gần như mọi thứ về nhóm. Với một nhóm không nguyên thủy, không có điều gì như thế: nhóm $D_4$ trên các đỉnh của một hình vuông chứa chuyển vị của hai đỉnh đối diện và chỉ có 8 phần tử.

## Từ một tập nhỏ đến nhiều điểm

Ý tưởng là xét một phần tử giữ cố định một tập lớn $Y$ các điểm. Các lũy thừa của nó tạo thành một nhóm con của nhóm con ổn định từng điểm $G_{(Y)}$. Nếu $G_{(Y)}$ tác động đủ tốt lên các điểm còn lại, thì ta có thể dịch $Y$ đi một chút và làm lớn dần tập mà trên đó ta kiểm soát được nhóm.

::: lemma lem:prim-jordan-set (Nguyên thủy trên phần còn lại) {lean="none: Mathlib có một định lý gần giống trong tệp về Jordan, và liên kết chưa được tạo"}
Cho $G$ là một nhóm hoán vị nguyên thủy trên $X$ với $|X| = n$. Cho $Y \subset X$ là một tập gồm $m$ điểm với $1 \le m \le n - 2$. Nếu $G_{(Y)}$ bắc cầu và nguyên thủy trên $X \setminus Y$, thì $G$ là $(m + 1)$-bắc cầu trên $X$.
:::

::: proof
Ta dùng quy nạp theo $m$. Đặt $Z = X \setminus Y$ và $H = G_{(Y)}$. Vậy $H$ giữ cố định mọi điểm của $Y$ và nguyên thủy trên $Z$, và $2 \le |Z| < n$.

Nếu $m = 1$, thì $H$ là nhóm con ổn định của một điểm, và nó bắc cầu trên phần còn lại. Vì $G$ bắc cầu, @lem:prim-one-point-more cho thấy $G$ là 2-bắc cầu.

Cho $m \ge 2$. Kế hoạch là dịch $Z$ bằng một phần tử $g$ sao cho $gZ$ chỉ có một điểm mới $w$. Khi đó $H$ và $gHg^{-1}$ cùng nhau tác động 2-bắc cầu lên $Z \cup \{w\}$, và ta có thể bỏ $w$ khỏi $Y$.

*Tìm $g$.* Tập $Z$ có ít nhất hai điểm và không phải là $X$. Vì $G$ nguyên thủy, $Z$ không phải là một khối. Vậy có các phần tử $g$ với $gZ \ne Z$ và $gZ \cap Z \ne \varnothing$. Trong mọi $g$ với $gZ \ne Z$, chọn một phần tử có $|gZ \cap Z|$ lớn nhất có thể, và đặt $E = Z \setminus gZ$. Vì $|gZ| = |Z|$, tập $gZ \setminus Z$ cũng có $|E|$ điểm. Ta khẳng định rằng $|E| = 1$.

Giả sử $|E| \ge 2$. Ta có $E \ne Z$, và $H$ nguyên thủy trên $Z$. Vậy $E$ không phải là một khối của $H$, và có một $h \in H$ với $hE \ne E$ và $hE \cap E \ne \varnothing$. Phần tử $h$ biến $Z$ thành chính nó và giữ cố định mỗi điểm nằm ngoài $Z$. Vậy tập $hgZ$ chứa mọi điểm của $gZ \setminus Z$, và phần của nó trong $Z$ là $Z \setminus hE$. Bây giờ hãy so sánh $hgZ$ với $gZ$. Chúng có chung $|E|$ điểm của $gZ \setminus Z$, và trong $Z$ chúng có chung các điểm nằm ngoài $E \cup hE$. Do đó
$$
|hgZ \cap gZ| = |E| + |Z| - |E \cup hE| = |Z| - |hE \setminus E| > |Z| - |E| = |gZ \cap Z| .
$$
Bất đẳng thức đúng vì $hE$ và $E$ có điểm chung. Đặt $g' = g^{-1}hg$. Khi đó $|g'Z \cap Z| = |hgZ \cap gZ| > |gZ \cap Z|$, và $g'Z \ne Z$ vì $hE \ne E$. Điều này mâu thuẫn với cách chọn $g$. Vậy $|E| = 1$.

*Làm lớn tập.* Gọi $w$ là điểm của $gZ \setminus Z$, và đặt $L = \langle H, gHg^{-1} \rangle$. Nhóm $gHg^{-1}$ bắc cầu trên $gZ$ và giữ cố định mọi điểm nằm ngoài $gZ$. Vậy $L$ giữ cố định mọi điểm của $Y \setminus \{w\}$. Các tập $Z$ và $gZ$ có một điểm chung, và hợp của chúng là $Z \cup \{w\}$. Vậy $L$ bắc cầu trên $Z \cup \{w\}$. Nhóm con ổn định của $w$ trong $L$ chứa $H$, và $H$ bắc cầu trên $Z$. Do đó $L$ là 2-bắc cầu trên $Z \cup \{w\}$, và nó nguyên thủy ở đó theo @prop:prim-two-transitive. Khi đó nhóm lớn hơn $G_{(Y \setminus \{w\})}$ cũng bắc cầu và nguyên thủy trên $Z \cup \{w\}$.

*Kết luận.* Tập $Y \setminus \{w\}$ có $m - 1 \ge 1$ điểm. Theo giả thiết quy nạp, $G$ là $m$-bắc cầu. Nhóm $G_{(Y)}$ của $m$ điểm thuộc $Y$ bắc cầu trên phần còn lại. Theo @lem:prim-one-point-more, $G$ là $(m + 1)$-bắc cầu.
:::

Tính nguyên thủy của $G_{(Y)}$ trên phần còn lại đã được dùng cho khẳng định $|E| = 1$. Nếu $G_{(Y)}$ chỉ bắc cầu trên $X \setminus Y$, thì kết luận yếu hơn. Ví dụ: nhóm affine của $\mathbb{F}_2^3$ là 3-bắc cầu trên 8 điểm. Nhóm con ổn định từng điểm của một mặt phẳng gồm 4 điểm bắc cầu trên 4 điểm còn lại. Nhưng nhóm không phải 5-bắc cầu, vì một ánh xạ giữ cố định ba điểm của một mặt phẳng thì giữ cố định cả điểm thứ tư.

## Các chu trình ngắn

::: theorem thm:prim-jordan-three (Chuyển vị và 3-chu trình) {lean="none: Mathlib có định lý này, và liên kết chưa được tạo"}
Cho $G$ là một nhóm hoán vị nguyên thủy bậc $n$. Nếu $G$ chứa một chuyển vị, thì $G = S_n$. Nếu $G$ chứa một 3-chu trình, thì $G \ge A_n$.
:::

::: proof
Cho $c \in G$ là một chu trình có độ dài $p$ với $p = 2$ hoặc $p = 3$, gọi $Z$ là tập gồm $p$ điểm mà nó di chuyển, và đặt $Y = X \setminus Z$. Nếu $n = p$, thì $G$ chứa $\langle c \rangle$, là $S_2$ hoặc $A_3$. Cho $n > p$. Nhóm $G_{(Y)}$ chứa $c$. Vậy nó bắc cầu trên $Z$, và nó nguyên thủy ở đó vì $p$ là số nguyên tố (@prop:prim-two-transitive). Theo @lem:prim-jordan-set với $m = n - p$, nhóm $G$ là $(n - p + 1)$-bắc cầu.

Nếu $p = 2$, thì $G$ là $(n - 1)$-bắc cầu, và @lem:prim-one-point-more cho $|G| \ge n(n - 1) \cdots 2 = n!$. Nếu $p = 3$, thì $G$ là $(n - 2)$-bắc cầu và $|G| \ge n!/2$. Vậy $G$ có chỉ số 1 hoặc 2 trong $S_n$, và nó chuẩn tắc. Trong nhóm $S_n/G$ có cấp nhiều nhất 2, mỗi 3-chu trình $a = (a^{2})^{2}$ trở thành một bình phương và do đó bằng 1. Vậy $G$ chứa mọi 3-chu trình, và các chu trình này sinh ra $A_n$ theo @prop:alt-three-cycles-generate.
:::

Theo định lý, trong một nhóm nguyên thủy không chứa $A_n$, mỗi phần tử khác 1 di chuyển ít nhất 4 điểm. Thường thì nó di chuyển nhiều hơn. Trong nhóm của hai cách tráo, có cấp 95040, mỗi phần tử khác 1 di chuyển ít nhất 8 trong 12 vị trí. Trong $\mathrm{PGL}_2(5)$, mỗi phần tử khác 1 di chuyển ít nhất 4 trong 6 điểm.

## Các chu trình có độ dài nguyên tố

::: theorem thm:prim-jordan-prime (Các chu trình có độ dài nguyên tố) {lean="none: Mathlib có định lý này, và liên kết chưa được tạo"}
Cho $G$ là một nhóm hoán vị nguyên thủy bậc $n$ chứa một chu trình có độ dài nguyên tố $p$ với $p \le n - 3$. Khi đó $G \ge A_n$.
:::

Đây là **định lý Jordan về nhóm nguyên thủy** được dùng nhiều nhất.

::: proof
Cho $c \in G$ là chu trình đó, $Z$ là tập gồm $p$ điểm mà nó di chuyển, $Y = X \setminus Z$, và $m = |Y| = n - p \ge 3$. Kế hoạch là tìm một phần tử của $G$ giao hoán với $c$ và hoán vị $Y$ như một 3-chu trình. Một lũy thừa của nó là một 3-chu trình trong $G$, và @thm:prim-jordan-three kết thúc chứng minh.

*Nhóm có tính bắc cầu cao.* Như trước đây, $H = G_{(Y)}$ chứa $c$, nên nó bắc cầu và nguyên thủy trên $p$ điểm của $Z$. Theo @lem:prim-jordan-set, $G$ là $(m + 1)$-bắc cầu. Nói riêng, nhóm con ổn định của tập $K = G_{\{Y\}}$ cảm sinh mọi hoán vị của $Y$. Nhóm $H$ là hạt nhân của tác động của $K$ lên $Y$, nên $H \trianglelefteq K$.

*Một nhóm con Sylow.* Đặt $P = \langle c \rangle$. Nhóm $H$ tác động trung thành lên $Z$, nên $|H|$ chia hết $p!$, và $p^2$ không chia hết $p!$. Do đó $P$ là một $p$-nhóm con Sylow của $H$. Lập luận Frattini (@prop:syl-frattini) cho $K = HN$ với $N = N_K(P)$. Vì $H$ giữ cố định mọi điểm của $Y$, nhóm $N$ cũng cảm sinh mọi hoán vị của $Y$.

*Một hoán tử.* Nhóm $N$ tác động lên $P$ bằng phép liên hợp, và hạt nhân là $C = C_K(P)$. Vậy $N/C$ đẳng cấu với một nhóm con của $\operatorname{Aut}(P)$, là nhóm abel theo @prop:hom-aut-cyclic. Do đó mỗi hoán tử của các phần tử của $N$ nằm trong $C$. Lấy ba điểm $y_1, y_2, y_3$ của $Y$, và lấy $a, b \in N$ cảm sinh các chuyển vị $(y_1\ y_2)$ và $(y_1\ y_3)$ trên $Y$. Hoán tử $d = aba^{-1}b^{-1}$ nằm trong $C$. Trên $Y$ nó cảm sinh bình phương của $(y_1\ y_2)(y_1\ y_3)$, và đó là một 3-chu trình.

*Một lũy thừa.* Trên $Z$, phần tử $d$ giao hoán với chu trình $c$. Nhóm $\langle c \rangle$ bắc cầu và abel trên $Z$, và theo @thm:prim-centralizer, tâm hóa tử của nó trong $\operatorname{Sym}(Z)$ có $p$ phần tử. Vậy $d$ tác động lên $Z$ như một lũy thừa của $c$, và $d^p$ giữ cố định mọi điểm của $Z$. Nếu $p \ne 3$, thì $d^p$ là một 3-chu trình trên $Y$, và nó là một phần tử của $G$ chỉ di chuyển ba điểm. Nếu $p = 3$, thì chính $c$ là một 3-chu trình. Trong cả hai trường hợp, $G \ge A_n$ theo @thm:prim-jordan-three.
:::

::: pitfall pit:prim-jordan-limits (Mọi điều kiện đều cần)
Cận $p \le n - 3$ không thể cải thiện. Nhóm $\mathrm{PGL}_2(5)$ bậc 6 chứa một chu trình có độ dài $5 = n - 1$. Nhóm $\mathrm{PGL}_2(8)$ bậc 9 có cấp 504 và chứa ánh xạ $x \mapsto ax$, trong đó $a$ có cấp 7. Đây là một chu trình có độ dài $7 = n - 2$. Một chu trình có độ dài $p = n$ nằm trong nhóm cyclic mà nó sinh ra.

Nhóm phải nguyên thủy. Các hoán vị $(1\ 2\ 3)$ và $(1\ 4)(2\ 5)(3\ 6)$ sinh ra một nhóm bắc cầu trên 6 điểm có chứa một 3-chu trình. Nhóm này chỉ có 18 phần tử, và các khối là $\{1, 2, 3\}$ và $\{4, 5, 6\}$.
:::

Còn các chu trình có độ dài không phải là số nguyên tố thì sao? Dùng định lý phân loại các nhóm đơn hữu hạn, người ta chứng minh được rằng một nhóm nguyên thủy có một chu trình giữ cố định ít nhất ba điểm thì chứa $A_n$ [@jones2014]. Với phép kiểm tra ở mục tiếp theo, chỉ cần các số nguyên tố là đủ.

::: check chk:prim-jordan
1. Một nhóm nguyên thủy bậc 10 chứa một hoán vị có kiểu chu trình $5 \cdot 2 \cdot 2 \cdot 1$. Chứng minh rằng nó chứa $A_{10}$.
2. Phần nào trong chứng minh của @thm:prim-jordan-prime không còn đúng khi $m = 2$?
3. Một nhóm bắc cầu bậc 7 chứa một chuyển vị. Đó là nhóm nào?
:::
