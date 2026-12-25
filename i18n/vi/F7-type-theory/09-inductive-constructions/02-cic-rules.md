---
title: "Các quy tắc"
source: content/F7-type-theory/09-inductive-constructions/02-cic-rules.md
source_hash: "2b2fb2e2"
translator: agent
reviewed_by: ""
---

Một phán đoán của phép tính này có hai phần ở bên trái. Ngữ cảnh $\Gamma$ chứa các biến cục bộ, như trong Chương 7. Môi trường toàn cục chứa các hằng, cùng với kiểu của chúng và, với một định nghĩa, giá trị của nó.

::: definition def:cic-environment (Môi trường toàn cục) {lean="none: thư viện này chỉ có môi trường cho một mảnh có sẵn Nat, chưa có khai báo quy nạp"}
Một **môi trường toàn cục** $\mathcal{E}$ là một danh sách hữu hạn các khai báo, mỗi khai báo thuộc một trong ba dạng:

1. một tiên đề $c : A$;
2. một định nghĩa $c : A := t$;
3. một khai báo quy nạp của một hàm tạo kiểu $T$ cùng các hàm tạo của nó, như trong @def:indt-declaration, thêm vào các hằng $T$, $T.c$ cho mỗi hàm tạo $c$, và các hàm đệ quy nguyên thủy $T.\mathrm{rec}$.

Mỗi tên được khai báo nhiều nhất một lần, và mỗi khai báo chỉ dùng các hằng được khai báo trước nó. Môi trường là hợp lệ khi, với mỗi khai báo, $A$ là một kiểu và $t : A$ trong môi trường đứng trước nó, và mỗi khai báo quy nạp thỏa mãn @def:cic-inductive ở đó.
:::

Các hằng của một môi trường có kiểu đóng, nên một hằng có thể được dùng trong mọi ngữ cảnh. Một định nghĩa $c : A := t$ cho bước δ $c \to_\delta t$.

::: definition def:cic-judgement (Các quy tắc) {lean="none: thư viện này chỉ có một mảnh với kiểu đơn, chưa có các loại và các kiểu phụ thuộc của sách"}
Các loại là $\mathrm{Sort}\,u$ với $u = 0, 1, 2, \dots$, trong đó $\mathrm{Prop} = \mathrm{Sort}\,0$ và $\mathrm{Type}\,u = \mathrm{Sort}\,(u+1)$. Đặt $\mathrm{imax}(u, 0) = 0$ và $\mathrm{imax}(u, v) = \max(u, v)$ với $v > 0$. Các hạng thức là các hạng thức của @def:dept-pts có thêm các hằng:
$$ t ::= x \mid c \mid \mathrm{Sort}\,u \mid \Pi x{:}t.t \mid \lambda x{:}t.t \mid t\,t. $$
Phán đoán $\mathcal{E}; \Gamma \vdash t : A$ được cho bởi các quy tắc
$$ \dfrac{}{\mathcal{E}; \Gamma \vdash \mathrm{Sort}\,u : \mathrm{Sort}\,(u+1)}\ \mathrm{sort} \qquad \dfrac{x : A \in \Gamma}{\mathcal{E}; \Gamma \vdash x : A}\ \mathrm{var} \qquad \dfrac{(c : A) \in \mathcal{E}}{\mathcal{E}; \Gamma \vdash c : A}\ \mathrm{const} $$
$$ \begin{gathered} \dfrac{\mathcal{E}; \Gamma \vdash A : \mathrm{Sort}\,u \quad \mathcal{E}; \Gamma, x : A \vdash B : \mathrm{Sort}\,v}{\mathcal{E}; \Gamma \vdash \Pi x{:}A.B : \mathrm{Sort}\,(\mathrm{imax}(u, v))}\ \Pi \\[8pt] \dfrac{\mathcal{E}; \Gamma, x : A \vdash b : B \quad \mathcal{E}; \Gamma \vdash \Pi x{:}A.B : \mathrm{Sort}\,u}{\mathcal{E}; \Gamma \vdash \lambda x{:}A.b : \Pi x{:}A.B}\ \lambda \end{gathered} $$
$$ \dfrac{\mathcal{E}; \Gamma \vdash f : \Pi x{:}A.B \quad \mathcal{E}; \Gamma \vdash a : A}{\mathcal{E}; \Gamma \vdash f\,a : B[x := a]}\ \mathrm{app} \qquad \dfrac{\mathcal{E}; \Gamma \vdash t : A \quad \mathcal{E}; \Gamma \vdash B : \mathrm{Sort}\,u \quad A \equiv B}{\mathcal{E}; \Gamma \vdash t : B}\ \mathrm{conv} $$
trong đó $\mathcal{E}$ hợp lệ, $\Gamma$ là một ngữ cảnh hợp lệ trong $\mathcal{E}$, và $(c : A) \in \mathcal{E}$ nghĩa là $\mathcal{E}$ khai báo $c$ với kiểu $A$. Phép chuyển đổi $\equiv$ là quan hệ tương đẳng nhỏ nhất trên các hạng thức chứa

1. các bước β $(\lambda x{:}A.b)\,a \to_\beta b[x := a]$;
2. các bước δ $c \to_\delta t$ với mỗi định nghĩa $c : A := t$ của $\mathcal{E}$;
3. các bước ι của các hàm đệ quy nguyên thủy của $\mathcal{E}$, như trong @def:indt-recursor;
4. các phương trình η $\lambda x{:}A.f\,x \equiv f$, trong đó $x$ không tự do trong $f$.
:::

Các quy tắc cho loại, Π, λ và phép áp dụng là các quy tắc của hệ kiểu thuần với các loại $\mathrm{Sort}\,u$, các tiên đề $\mathrm{Sort}\,u : \mathrm{Sort}\,(u+1)$ và các quy tắc $(u, v, \mathrm{imax}(u, v))$. Quy tắc cho Π có hai trường hợp. Nếu $B$ là một mệnh đề, thì $v = 0$ và $\Pi x{:}A.B$ là một mệnh đề, bất kể loại của $A$ là gì: đây là tính phi vị từ của `Prop`, quy tắc $(\square, *)$ của phép tính các cấu trúc. Ngược lại, cấp là giá trị lớn nhất, và phân cấp phía trên `Prop` là vị từ: $\Pi x{:}\mathrm{Type}.\,x$ có kiểu $\mathrm{Type}\,1$, chứ không phải $\mathrm{Type}$. Tiên đề $\mathrm{Sort}\,u : \mathrm{Sort}\,u$ sẽ dẫn tới nghịch lý của Girard, mà Chương 10 dựng lên.

Mỗi bước ι là một phép tính của một hàm đệ quy nguyên thủy trên một hàm tạo. Với hàm đệ quy nguyên thủy của `Nat`, với động cơ $M$ và các trường hợp $z$ và $s$, hai bước đó là
$$ \mathrm{Nat.rec}\,M\,z\,s\,\mathrm{Nat.zero} \to_\iota z, \qquad \mathrm{Nat.rec}\,M\,z\,s\,(\mathrm{Nat.succ}\,n) \to_\iota s\,n\,(\mathrm{Nat.rec}\,M\,z\,s\,n). $$
Phương trình η là một phần của phép chuyển đổi trong Lean, và làm cho $\lambda x{:}\mathrm{Nat}.\,\mathrm{Nat.succ}\,x$ bằng $\mathrm{Nat.succ}$. Nó không phải là một bước của quan hệ viết lại $\to$: trong chương này $\to$ là hợp của $\to_\beta$, $\to_\delta$ và $\to_\iota$, và $\twoheadrightarrow$ là bao đóng phản xạ và bắc cầu của nó. @fig:cic-conversion cho thấy cả bốn trên một ví dụ.

::: figure fig:cic-conversion {fig=f7-cic-conversion width=1.0}
Bốn dạng chuyển đổi trên một ví dụ, với `Nat.add` là định nghĩa add của @eq:cic-add. Phương trình η biến `Nat.succ` thành một λ-hạng thức. Một bước δ mở `Nat.add` ra, hai bước β đặt các đối số vào chỗ, và hàm đệ quy nguyên thủy tính trên $1 = \mathrm{Nat.succ}\,0$ bằng một bước ι, hai bước β và một bước ι. Nhân in ra cùng các bước đó.
:::

Trong chương này $\mathrm{add}$ là định nghĩa
$$ \mathrm{add} : \mathrm{Nat} \to \mathrm{Nat} \to \mathrm{Nat} := \lambda (n\,m : \mathrm{Nat}).\,\mathrm{Nat.rec}\,(\lambda \_.\,\mathrm{Nat})\,n\,(\lambda (k\,\mathit{ih} : \mathrm{Nat}).\,\mathrm{Nat.succ}\,\mathit{ih})\,m, $$ {#eq:cic-add}
đệ quy trên đối số thứ hai của nó, như `Nat.add` của Lean. Một bước δ, hai bước β và một bước ι cho $\mathrm{add}\,n\,0 \twoheadrightarrow n$, nên $\mathrm{Eq}\,\mathrm{Nat}\,(\mathrm{add}\,n\,0)\,n \equiv \mathrm{Eq}\,\mathrm{Nat}\,n\,n$. Hạng thức $\mathrm{add}\,0\,n$ bị kẹt: hàm đệ quy nguyên thủy của nó chờ $n$ trở thành một hàm tạo.

::: check chk:cic-rules
1. $\Pi A{:}\mathrm{Prop}.\,A$ có loại nào, và $\Pi A{:}\mathrm{Type}.\,A$ có loại nào?
2. Hãy viết các bước biến $\mathrm{add}\,2\,0$ thành $2$.
:::
