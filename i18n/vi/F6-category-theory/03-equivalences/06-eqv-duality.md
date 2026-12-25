---
title: Các đối ngẫu
source: content/F6-category-theory/03-equivalences/06-eqv-duality.md
source_hash: "0ad35b57"
translator: agent
reviewed_by: ""
---

Một số tương đương hữu ích nhất đảo ngược chiều các mũi tên. Một không gian và không gian đối ngẫu của nó, một tập và tập lũy thừa của nó, một nhóm và các đặc trưng của nó: trong mỗi trường hợp, một ánh xạ theo chiều này cho một ánh xạ theo chiều kia.

## Các tương đương đối ngẫu

::: definition def:eqv-dual (Tương đương đối ngẫu)
Một **tương đương đối ngẫu** giữa $\mathcal{C}$ và $\mathcal{D}$ là một tương đương phạm trù $\mathcal{C}^{\mathrm{op}} \simeq \mathcal{D}$. Khi đó $\mathcal{C}$ và $\mathcal{D}$ là **tương đương đối ngẫu**.
:::

::: lean def:eqv-dual
:::

Viết ra cụ thể, một tương đương đối ngẫu là một cặp hàm tử phản biến $F \colon \mathcal{C} \to \mathcal{D}$ và $G \colon \mathcal{D} \to \mathcal{C}$ cùng các đẳng cấu tự nhiên $1_{\mathcal{C}} \cong G \circ F$ và $1_{\mathcal{D}} \cong F \circ G$. Hợp thành của hai hàm tử phản biến là hiệp biến, nên cả hai hợp thành đều là hàm tử theo nghĩa thông thường. Theo tiêu chuẩn, một hàm tử phản biến là một phần của một tương đương đối ngẫu khi và chỉ khi mỗi ánh xạ $\mathcal{C}(X, Y) \to \mathcal{D}(F(Y), F(X))$ là một song ánh và mỗi vật của $\mathcal{D}$ đẳng cấu với một $F(X)$ nào đó.

## Không gian hữu hạn chiều

::: theorem thm:eqv-dual-vect (Không gian đối ngẫu là một đối ngẫu)
Hàm tử $V \mapsto V^{*}$, $T \mapsto T'$ là một tương đương đối ngẫu của $\mathsf{FinVect}_K$ với chính nó. Vậy $\mathsf{FinVect}_K^{\mathrm{op}} \simeq \mathsf{FinVect}_K$.
:::

::: proof
Cho $D \colon \mathsf{FinVect}_K^{\mathrm{op}} \to \mathsf{FinVect}_K$ là hàm tử không gian đối ngẫu, và lấy chính $D$, đọc như một hàm tử phản biến theo chiều ngược lại, làm ứng viên cho nghịch đảo. Cả hai hợp thành đều biến $V$ thành $V^{**}$ và $T$ thành $T''$. Các ánh xạ lấy giá trị $E_V \colon V \to V^{**}$ là tự nhiên theo @thm:fnt-double-dual, và chúng là đẳng cấu khi số chiều hữu hạn (A2, @thm:dual-double-dual). Vậy $E$ là một đẳng cấu tự nhiên $1 \Rightarrow D \circ D^{\mathrm{op}}$ giữa các hàm tử trên $\mathsf{FinVect}_K$. Đọc trong phạm trù đối, các nghịch đảo $E_V^{-1}$ cho một đẳng cấu tự nhiên $1 \Rightarrow D^{\mathrm{op}} \circ D$ trên $\mathsf{FinVect}_K^{\mathrm{op}}$. @fig:eqv-dual-vect cho thấy hình vuông tự nhiên của $E$.
:::

::: lean thm:eqv-dual-vect
:::

Hai hướng của đại số tuyến tính gặp nhau ở đây. Chương 2 đã chỉ ra rằng trên $\mathbb{Q}$ không có họ đẳng cấu $V \to V^{*}$ nào là tự nhiên (@thm:fnt-no-natural-dual). Định lý này nói một điều khác: phạm trù tương đương với phạm trù đối của nó, và tương đương đó chính là phép lấy đối ngẫu. Một không gian con $U \subseteq V$ đi tới một thương $V^{*} \to U^{*}$, một ánh xạ đơn ánh đi tới một ánh xạ toàn ánh, và hạt nhân của $T$ ứng với đối hạt nhân của $T'$.

::: figure fig:eqv-dual-vect {fig=f6-eqv-dual-vect width=0.8}
Không gian đối ngẫu đảo ngược chiều các mũi tên. Hàng trên: một ánh xạ tuyến tính $T \colon V \to W$. Hàng giữa: ánh xạ đối ngẫu $T' \colon W^{*} \to V^{*}$ của nó. Hàng dưới: $T'' \colon V^{**} \to W^{**}$, với các ánh xạ lấy giá trị vẽ màu nhấn. Chương trình làm việc trên trường hai phần tử, với $V = K^2$ và $W = K^3$. Nó kiểm tra rằng $T \mapsto T'$ là một song ánh giữa $64$ ánh xạ tuyến tính $V \to W$ và $64$ ánh xạ tuyến tính $W^{*} \to V^{*}$, và rằng $T'' \circ E_V = E_W \circ T$ với mỗi ánh xạ đó.
:::

## Tập hữu hạn và đại số Boole

Một đại số Boole là một tập $B$ với các phép toán $\wedge$ và $\vee$, một phép lấy phần bù $b \mapsto b'$ và các phần tử $0$ và $1$. Các phép toán $\wedge$ và $\vee$ có tính kết hợp, giao hoán và phân phối đối với nhau, và $b \vee 0 = b \wedge 1 = b$, $b \vee b' = 1$ và $b \wedge b' = 0$. Tập lũy thừa $\mathcal{P}(X)$ với $\cap$, $\cup$, phép lấy phần bù, $\varnothing$ và $X$ là ví dụ chính. Mọi luật về các tập con của một tập chỉ dùng các phép toán này đều suy ra được từ các tiên đề. Thứ tự $b \le c$ nghĩa là $b \wedge c = b$. Một đồng cấu đại số Boole giữ $\wedge$, $\vee$, phép lấy phần bù, $0$ và $1$. Gọi $\mathsf{FinBool}$ là phạm trù các đại số Boole hữu hạn và các đồng cấu giữa chúng.

Một ánh xạ $f \colon X \to Y$ cho nghịch ảnh $f^{-1} \colon \mathcal{P}(Y) \to \mathcal{P}(X)$, và $f^{-1}$ giữ phép giao, phép hợp và phần bù. Đây là hàm tử tập lũy thừa phản biến của Chương 2, nay lấy giá trị trong $\mathsf{FinBool}$.

::: theorem thm:eqv-boolean (Tập hữu hạn và đại số Boole hữu hạn) {lean="none: thư viện này có hàm tử, nhưng chưa có chứng minh rằng nó là một tương đương"}
Hàm tử phản biến $\mathcal{P} \colon \mathsf{FinSet} \to \mathsf{FinBool}$, $X \mapsto \mathcal{P}(X)$, $f \mapsto f^{-1}$, là một tương đương đối ngẫu. Vậy $\mathsf{FinSet}^{\mathrm{op}} \simeq \mathsf{FinBool}$.
:::

::: proof
*Đầy và trung thành.* Cho $X$ và $Y$ là các tập hữu hạn và $h \colon \mathcal{P}(X) \to \mathcal{P}(Y)$ là một đồng cấu. Các tập $h(\{x\})$, $x \in X$, đôi một rời nhau, vì $\{x\} \cap \{x_1\} = \varnothing$ khi $x \ne x_1$ và $h(\varnothing) = \varnothing$. Hợp của chúng là $h(X) = Y$, vì $X$ là hợp hữu hạn của các điểm của nó. Vậy mỗi $y \in Y$ nằm trong đúng một tập $h(\{x\})$, và ta đặt $f(y) = x$. Khi đó $h(S)$ là hợp của các $h(\{x\})$ với $x \in S$, tức là $\{y : f(y) \in S\} = f^{-1}(S)$. Vậy $h = f^{-1}$. Ánh xạ $f$ được xác định bởi $h$, vì $f^{-1}(\{x\}) = h(\{x\})$. Vậy $f \mapsto f^{-1}$ là một song ánh từ tập các ánh xạ $Y \to X$ đến tập các đồng cấu $\mathcal{P}(X) \to \mathcal{P}(Y)$.

*Mỗi đại số Boole hữu hạn là một tập lũy thừa.* Cho $B$ hữu hạn. Một nguyên tử là một phần tử cực tiểu của $B \setminus \{0\}$. Gọi $A$ là tập các nguyên tử và đặt $h(b) = \{a \in A : a \le b\}$. Với một nguyên tử $a$ và một $b$ bất kỳ, phần tử $a \wedge b$ bằng $0$ hoặc $a$, vì $a \wedge b \le a$. Nếu $a \wedge b = 0$ thì $a = a \wedge (b \vee b') = a \wedge b'$. Vậy $a$ nằm dưới $b$ hoặc dưới $b'$, và không nằm dưới cả hai, vì $b \wedge b' = 0$. Do đó $h(b') = A \setminus h(b)$. Ngoài ra $a \le b \wedge c$ khi và chỉ khi $a \le b$ và $a \le c$, nên $h(b \wedge c) = h(b) \cap h(c)$. Theo các luật De Morgan, $h$ cũng giữ $\vee$, và $h(0) = \varnothing$, $h(1) = A$. Vậy $h$ là một đồng cấu $B \to \mathcal{P}(A)$.

Mỗi phần tử $b \ne 0$ có một nguyên tử nằm dưới nó, vì $B$ hữu hạn. Nếu $b \ne c$ thì $b \wedge c' \ne 0$ hoặc $c \wedge b' \ne 0$, vì nếu không thì $b \le c \le b$. Một nguyên tử nằm dưới $b \wedge c'$ thuộc $h(b)$ và không thuộc $h(c)$, nên $h$ là đơn ánh. Với $S \subseteq A$, gọi $s$ là cận trên nhỏ nhất của $S$. Một nguyên tử $a \notin S$ gặp mỗi $t \in S$ tại $0$, vì $a \wedge t$ hoặc bằng $0$, hoặc bằng cả $a$ lẫn $t$. Vậy $a \wedge s = 0$ theo tính phân phối, và $h(s) = S$. Do đó $h$ là một đẳng cấu $B \cong \mathcal{P}(A)$, và $\mathcal{P}$ đạt tới mọi vật sai khác đẳng cấu.
:::

Vậy một đại số Boole hữu hạn có $2^n$ phần tử, và một đồng cấu $\mathcal{P}(X) \to \mathcal{P}(Y)$ là nghịch ảnh của đúng một ánh xạ $Y \to X$. Có $|X|^{|Y|}$ đồng cấu như vậy. @fig:eqv-boolean cho thấy một đồng cấu trong số đó.

::: figure fig:eqv-boolean {fig=f6-eqv-boolean width=0.85}
Nghịch ảnh của ánh xạ $f \colon \{1, 2, 3\} \to \{a, b\}$ với $f(1) = f(2) = a$ và $f(3) = b$. Bên trái: đại số Boole $\mathcal{P}(\{a, b\})$ vẽ thành một hình vuông. Bên phải: $\mathcal{P}(\{1, 2, 3\})$ vẽ thành một hình lập phương. Các mũi tên màu nhấn biến $\{a\}$ thành $\{1, 2\}$ và $\{b\}$ thành $\{3\}$. Chương trình kiểm tra rằng $f^{-1}$ là một đồng cấu, và đếm mọi đồng cấu từ $\mathcal{P}(\{a, b\})$ đến $\mathcal{P}(\{1, 2, 3\})$: có $2^3 = 8$ đồng cấu, mỗi đồng cấu ứng với một ánh xạ $\{1, 2, 3\} \to \{a, b\}$.
:::

Khi viết các tập con thành mặt nạ bit, nghịch ảnh là một vòng lặp ngắn. Bit $i$ của mặt nạ của $f^{-1}(S)$ được bật khi bit $f(i)$ của mặt nạ của $S$ được bật.

::: algorithm alg:eqv-boolean (Nghịch ảnh trên mặt nạ bit)
1. với mỗi tập con $S$ của $\{0, \dots, n - 1\}$, viết thành một mặt nạ từ $0$ đến $2^n - 1$
2. | với mỗi $i$ từ $0$ đến $m - 1$
3. | | nếu $f(i) \in S$, đưa $i$ vào $f^{-1}(S)$
:::

::: lean alg:eqv-boolean
:::

```go file=examples/F6/equiv/equiv.go region=boolean
out := make([]int, 1<<n)
for S := range out {
    for i, v := range f {
        if S&(1<<v) != 0 {
            out[S] |= 1 << i // i is in f^{-1}(S) when f(i) is in S
        }
    }
}
```

Phép thử `TestInverseImageIsABooleanMap` lấy $f = (0, 0, 1)$ từ ba điểm đến hai điểm. Nó kiểm tra rằng bảng giữ phần bù, phép hợp và phép giao, biến $\varnothing$ thành $\varnothing$, và biến toàn bộ tập thành toàn bộ tập.

## Nhóm abel hữu hạn

Với một nhóm abel hữu hạn $A$, nhóm các đặc trưng là $\widehat{A} = \operatorname{Hom}(A, \mathbb{Q}/\mathbb{Z})$, như trong @exr:fnt-character-dual.

::: proposition prop:eqv-finite-abelian (Các nhóm abel hữu hạn đối ngẫu với chính chúng) {lean="none: Mathlib cho song ánh đối ngẫu kép với từng nhóm abel hữu hạn, nhưng không có phạm trù các nhóm abel hữu hạn, không có hàm tử đối ngẫu và không có đẳng cấu đối ngẫu kép tự nhiên, và việc xây dựng chúng thì dài"}
Hàm tử phản biến $A \mapsto \widehat{A}$ là một tương đương đối ngẫu của phạm trù các nhóm abel hữu hạn với chính nó.
:::

::: proof
Theo @exr:fnt-character-dual, $A \mapsto \widehat{A}$ là một hàm tử phản biến từ phạm trù các nhóm abel hữu hạn vào chính nó, và các ánh xạ $A \to \widehat{\widehat{A}}$ tạo thành một đẳng cấu tự nhiên từ hàm tử đồng nhất đến hàm tử hợp thành. Đây là chứng minh của @thm:eqv-dual-vect với $\mathbb{Q}/\mathbb{Z}$ thay cho $K$.
:::

Như với không gian vectơ, $A \cong \widehat{A}$ với mỗi nhóm abel hữu hạn, thông qua các nhân tử bất biến của nó, nhưng không có đẳng cấu nào như vậy là tự nhiên (@exr:fnt-character-dual).

## Ba đối ngẫu nổi tiếng

Các đối ngẫu của mục này có các phiên bản lớn, mỗi phiên bản là một định lý chính trong lĩnh vực của nó. Ở đây ta chỉ nêu tên chúng và không chứng minh.

1. *Stone.* Mọi đại số Boole đều đẳng cấu với đại số các tập con vừa đóng vừa mở của một không gian Hausdorff compact có một cơ sở gồm các tập như vậy. Các đại số Boole tương đương đối ngẫu với các không gian này [@stone1936; @stone1937]. Với một đại số Boole hữu hạn, không gian đó là không gian rời rạc hữu hạn gồm các nguyên tử của nó, và đó là @thm:eqv-boolean.
2. *Gelfand.* Các $C^{*}$-đại số giao hoán có đơn vị tương đương đối ngẫu với các không gian Hausdorff compact, qua $X \mapsto C(X, \mathbb{C})$.
3. *Pontryagin.* Các nhóm abel compact địa phương tương đương đối ngẫu với chính chúng, qua các đặc trưng lấy giá trị trong đường tròn. Với một nhóm hữu hạn, đó là các đặc trưng của @prop:eqv-finite-abelian, vì các phần tử có cấp hữu hạn của đường tròn $\mathbb{R}/\mathbb{Z}$ tạo thành $\mathbb{Q}/\mathbb{Z}$, và một đặc trưng của một nhóm hữu hạn lấy giá trị trong số các phần tử đó.

Trong mỗi trường hợp, một không gian được mô tả bởi một đại số các hàm trên nó, và một ánh xạ giữa các không gian được mô tả bởi ánh xạ giữa các đại số mà nó cảm sinh, ánh xạ này đi theo chiều ngược lại.

::: check chk:eqv-duality
1. Qua đối ngẫu của @thm:eqv-dual-vect, một ánh xạ tuyến tính đơn ánh trở thành gì? Không gian không trở thành gì?
2. Có bao nhiêu đồng cấu đại số Boole từ $\mathcal{P}(\{1, 2\})$ đến $\mathcal{P}(\{1, 2, 3\})$? Từ $\mathcal{P}(\{1, 2, 3\})$ đến $\mathcal{P}(\{1, 2\})$?
3. Tập hữu hạn nào ứng với đại số Boole có $2$ phần tử? Tập nào ứng với đại số Boole có $1$ phần tử?
:::
