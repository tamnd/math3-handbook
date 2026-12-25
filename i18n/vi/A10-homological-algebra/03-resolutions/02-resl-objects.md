---
title: "Vật xạ ảnh và vật nội xạ"
source: content/A10-homological-algebra/03-resolutions/02-resl-objects.md
source_hash: "661739a1"
translator: agent
reviewed_by: ""
---

## Các định nghĩa

Môđun xạ ảnh và môđun nội xạ có một định nghĩa chỉ dùng các mũi tên (@def:proj-projective, @def:injf-injective), nên ta có thể chép lại nó.

::: definition def:resl-projective-injective (Vật xạ ảnh và vật nội xạ)
Cho $\mathcal{A}$ là một phạm trù abel. Một vật $P$ là một **vật xạ ảnh** khi với mỗi toàn cấu $g\colon B \to C$ và mỗi $x\colon P \to C$ có một $y\colon P \to B$ với $gy = x$. Một vật $I$ là một **vật nội xạ** khi với mỗi đơn cấu $f\colon A \to B$ và mỗi $x\colon A \to I$ có một $y\colon B \to I$ với $yf = x$.
:::

::: lean def:resl-projective-injective
:::

Một vật nội xạ của $\mathcal{A}$ là một vật xạ ảnh của phạm trù abel $\mathcal{A}^{\mathrm{op}}$. Vậy mỗi khẳng định về vật xạ ảnh có một đối ngẫu. Vật $P$ là xạ ảnh đúng khi hàm tử khớp trái $\operatorname{Hom}(P, -)$ là khớp, và $I$ là nội xạ đúng khi $\operatorname{Hom}(-, I)$ gửi các dãy khớp ngắn đến các dãy khớp ngắn (@thm:abc-hom-left-exact). Một tổng trực tiếp các vật xạ ảnh là xạ ảnh, và một hạng tử trực tiếp của một vật xạ ảnh cũng vậy. Một tích các vật nội xạ là nội xạ (@exr:resl-product). Một đơn cấu $I \to B$ từ một vật nội xạ chẻ ra, vì $1_I$ mở rộng được lên $B$, và một toàn cấu đến một vật xạ ảnh chẻ ra.

::: definition def:resl-enough (Đủ vật xạ ảnh, đủ vật nội xạ)
Phạm trù $\mathcal{A}$ có **đủ vật xạ ảnh** khi mỗi vật $A$ có một toàn cấu $P \to A$ từ một vật xạ ảnh. Nó có **đủ vật nội xạ** khi mỗi vật $A$ có một đơn cấu $A \to I$ vào một vật nội xạ.
:::

::: lean def:resl-enough
:::

Các môđun trên một vành có cả hai: mỗi môđun là một thương của một môđun tự do, và nó nhúng vào một môđun nội xạ (@thm:injf-enough-injectives). Trong phạm trù các nhóm abel hữu hạn chỉ $0$ là xạ ảnh (@exr:resl-finite-groups), và theo đối ngẫu $\operatorname{Hom}(-, \mathbb{Q}/\mathbb{Z})$ chỉ $0$ là nội xạ. @sec:resl-enough-injectives tìm ra một phạm trù có đủ vật nội xạ nhưng có quá ít vật xạ ảnh.

## Giải thức

::: definition def:resl-resolution (Giải thức trong một phạm trù abel)
Cho $M$ là một vật của $\mathcal{A}$, đọc như một phức với $M$ ở bậc $0$.

1. Một *giải thức xạ ảnh* của $M$ là một phức $P$ các vật xạ ảnh với $P^i = 0$ với $i > 0$, và một tựa đẳng cấu $\varepsilon\colon P \to M$.
2. Một **giải thức nội xạ** của $M$ là một phức $I$ các vật nội xạ với $I^i = 0$ với $i < 0$, và một tựa đẳng cấu $\eta\colon M \to I$.

Một giải thức có *độ dài* không quá $n$ khi các số hạng $P^{-i}$, hay $I^i$, của nó bằng $0$ với $i > n$.
:::

::: lean def:resl-resolution
:::

Ta viết $P_n = P^{-n}$ cho các số hạng của một giải thức xạ ảnh, như A6, và $d_n\colon P_n \to P_{n-1}$ cho các ánh xạ của nó. Cấu xạ $\varepsilon$ là một tựa đẳng cấu đúng khi dãy
$$ \cdots \to P_2 \xrightarrow{d_2} P_1 \xrightarrow{d_1} P_0 \xrightarrow{\varepsilon} M \to 0 $$ {#eq:resl-projective-row}
là khớp. Theo cùng cách, $0 \to M \to I^0 \to I^1 \to \cdots$ là khớp với một giải thức nội xạ. Với môđun, đây là @def:proj-resolution của A6.

Nếu $\mathcal{A}$ có đủ vật xạ ảnh, mỗi $M$ có một giải thức xạ ảnh. Chọn một toàn cấu $\varepsilon\colon P_0 \to M$, rồi một toàn cấu $P_1 \to \ker \varepsilon$, rồi một toàn cấu $P_2 \to \ker d_1$, và cứ thế. Ảnh của mỗi $P_{n+1} \to P_n$ là $\ker d_n$, nên hàng này là khớp. Nếu $\mathcal{A}$ có đủ vật nội xạ, mỗi $M$ có một giải thức nội xạ, theo các bước đối ngẫu: $I^0 \supseteq M$, rồi $I^1 \supseteq I^0/M$, và cứ thế.

::: example ex:resl-z-injective (Các số nguyên)
Nhóm $\mathbb{Q}$ chia được, nên nó nội xạ (@thm:injf-pid-divisible), và $\mathbb{Z} \subseteq \mathbb{Q}$. Thương $\mathbb{Q}/\mathbb{Z}$ chia được, nên nó đã nội xạ. Do đó $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ là một giải thức nội xạ của $\mathbb{Z}$ có độ dài $1$. Theo cùng cách, $0 \to \mathbb{Z}/n \to \mathbb{Q}/\mathbb{Z} \xrightarrow{n} \mathbb{Q}/\mathbb{Z} \to 0$ là một giải thức nội xạ của $\mathbb{Z}/n$ với $n \geq 1$, với $1 \mapsto 1/n$.
:::

## Hàm tử liên hợp

Trong A6 các môđun nội xạ đầu tiên là $\operatorname{Hom}_{\mathbb{Z}}(R, D)$ với $D$ chia được. Hàm tử $\operatorname{Hom}_{\mathbb{Z}}(R, -)$ là liên hợp phải của hàm tử khớp quên đi tác động của $R$. Đây là lý do tổng quát.

::: proposition prop:resl-adjoint (Liên hợp của hàm tử khớp)
Cho $F\colon \mathcal{A} \to \mathcal{B}$ và $G\colon \mathcal{B} \to \mathcal{A}$ là các hàm tử cộng tính giữa các phạm trù abel, với $F$ là liên hợp trái của $G$.

1. Nếu $F$ là khớp, $G$ gửi các vật nội xạ đến các vật nội xạ.
2. Nếu $G$ là khớp, $F$ gửi các vật xạ ảnh đến các vật xạ ảnh.
:::

::: proof
Cho $F$ là khớp, cho $J$ là nội xạ trong $\mathcal{B}$, cho $f\colon A \to A'$ là đơn cấu và $x\colon A \to G(J)$. Theo phép liên hợp, $x$ ứng với một cấu xạ $x'\colon F(A) \to J$. Cấu xạ $F(f)$ là đơn cấu, nên $x' = y'F(f)$ với một $y'\colon F(A') \to J$ nào đó. Cho $y\colon A' \to G(J)$ ứng với $y'$. Phép liên hợp tự nhiên theo $A$, nên $yf$ ứng với $y'F(f) = x'$. Do đó $yf = x$. Phần 2 là khẳng định đối ngẫu.
:::

::: lean prop:resl-adjoint
:::

::: example ex:resl-adjoints (Ba cách dùng)
1. Cho $R \to S$ là một ánh xạ vành. Phép hạn chế từ $S$-môđun về $R$-môđun là khớp, và nó có liên hợp trái $S \otimes_R -$ và liên hợp phải $\operatorname{Hom}_R(S, -)$ (@thm:hadj-scalars, @thm:hadj-adjunction). Vậy $S \otimes_R -$ giữ các môđun xạ ảnh, và $\operatorname{Hom}_R(S, -)$ giữ các môđun nội xạ.
2. Nếu $S$ phẳng khi xem là một $R$-môđun phải, $S \otimes_R -$ là khớp. Vậy một $S$-môđun nội xạ là nội xạ trên $R$.
3. Cho $x$ là một điểm của một không gian $X$. Thớ tại $x$ là một hàm tử khớp từ các bó nhóm abel đến các nhóm abel (@thm:shv-abelian). Liên hợp phải của nó là hàm tử bó chọc trời $x_\ast$ (@sec:resl-enough-injectives). Vậy $x_\ast D$ là một bó nội xạ với mỗi nhóm chia được $D$.
:::

Tính khớp là cần thiết. Phép hạn chế dọc theo $\mathbb{Z} \to \mathbb{Z}/2$ là liên hợp phải của $- \otimes \mathbb{Z}/2$, một hàm tử không khớp, và nó gửi $\mathbb{Z}/2$-môđun nội xạ $\mathbb{Z}/2$ đến một nhóm không chia được.

::: check chk:resl-objects
1. $0$ có xạ ảnh và nội xạ trong mọi phạm trù abel không?
2. Mỗi không gian vectơ trên một trường là xạ ảnh và nội xạ. Giải thức xạ ảnh ngắn nhất của một không gian vectơ là gì?
3. Cho $f\colon P \to M$ là toàn cấu với $P$ xạ ảnh, và cho $M$ là xạ ảnh. Vì sao $\ker f$ là xạ ảnh?
:::
