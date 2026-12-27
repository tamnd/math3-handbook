---
title: "Các mảnh hữu hạn"
source: content/F8-model-theory/09-fraisse-limits/02-frai-age.md
source_hash: "9f9d873b"
translator: agent
reviewed_by: ""
---

Ta đã tìm ra đồ thị ngẫu nhiên từ các mảnh hữu hạn của nó: mỗi đồ thị hữu hạn nằm trong nó, và mỗi mảnh mở rộng được theo mọi cách có thể. Mục này thu thập các mảnh của một cấu trúc tùy ý và hỏi xem những lớp mảnh nào có thể xuất hiện.

## Các giả thiết chung

Trong chương này, $\mathcal{L}$ là một ngôn ngữ đếm được, và “đếm được” có nghĩa là hữu hạn hoặc có cỡ $\aleph_0$. Như trong F2, miền của một cấu trúc khác rỗng. Một *phép nhúng* của $\mathfrak{A}$ vào $\mathfrak{B}$ là một đẳng cấu từ $\mathfrak{A}$ lên một cấu trúc con của $\mathfrak{B}$, như trong Chương 1.

Cho $\mathfrak{M}$ là một cấu trúc và $X \subseteq M$. Nếu $X$ khác rỗng, hoặc nếu $\mathcal{L}$ có một ký hiệu hằng, thì giao của mọi cấu trúc con của $\mathfrak{M}$ chứa $X$ lại là một cấu trúc con. Đó là *cấu trúc con sinh bởi* $X$, viết là $\langle X \rangle$. Các phần tử của nó là các giá trị $t(a)$ của các $\mathcal{L}$-hạng thức $t$ tại các bộ $a$ trong $X$, vì các giá trị này tạo thành một cấu trúc con, và mỗi cấu trúc con chứa $X$ đều chứa chúng. Một cấu trúc là *hữu hạn sinh* nếu nó sinh bởi một tập hữu hạn. Trong một ngôn ngữ đếm được, có đếm được hạng thức, nên một cấu trúc hữu hạn sinh là đếm được.

Trong một ngôn ngữ chỉ gồm các ký hiệu quan hệ, cấu trúc con sinh bởi $X$ là $X$ cùng với các quan hệ cảm sinh. Vậy các cấu trúc hữu hạn sinh chính là các cấu trúc hữu hạn, và cấu trúc nhỏ nhất trong số đó có một phần tử. Khi có các ký hiệu hàm thì hai khái niệm này khác nhau. Nhóm $(\mathbb{Z}, +, -, 0)$ sinh bởi $1$ và là nhóm vô hạn. Lấy một không gian vectơ trên trường $\mathbb{F}_q$ có $q$ phần tử, trong ngôn ngữ có $+$, $0$ và một hàm một ngôi cho mỗi vô hướng. Không gian ấy hữu hạn sinh khi và chỉ khi nó có số chiều hữu hạn, và khi đó nó hữu hạn. Ta xét các đại số Boole trong Mục 9.4.

Từ đây trở đi, $\mathcal{K}$ là một lớp các $\mathcal{L}$-cấu trúc hữu hạn sinh. Lớp này khác rỗng, và nó đóng đối với phép đẳng cấu: một cấu trúc đẳng cấu với một cấu trúc thuộc $\mathcal{K}$ thì cũng thuộc $\mathcal{K}$. Ta nói rằng $\mathcal{K}$ có *đếm được lớp đẳng cấu* nếu có một lớp con đếm được của $\mathcal{K}$ sao cho mỗi cấu trúc thuộc $\mathcal{K}$ đẳng cấu với một cấu trúc thuộc lớp con ấy.

## Tuổi

::: definition def:frai-age (Tuổi)
Ta định nghĩa **tuổi của một cấu trúc** (age) $\mathfrak{M}$, viết là $\operatorname{Age}(\mathfrak{M})$, là lớp gồm mọi $\mathcal{L}$-cấu trúc hữu hạn sinh có một phép nhúng vào $\mathfrak{M}$.
:::

::: example ex:frai-ages (Một số ví dụ về tuổi)

1. Tuổi của $(\mathbb{Q}, <)$ là lớp tất cả các thứ tự tuyến tính hữu hạn. Mỗi thứ tự tuyến tính hữu hạn có $n$ phần tử đẳng cấu với $\{1, \dots, n\}$, và tập này nằm trong $\mathbb{Q}$.
2. Tuổi của một tập vô hạn trong ngôn ngữ rỗng là lớp tất cả các tập hữu hạn.
3. Tuổi của đồ thị ngẫu nhiên là lớp tất cả các đồ thị hữu hạn. Một đồ thị hữu hạn có $n$ đỉnh nhúng được vào $\mathfrak{R}$ theo các bước của Mục 9.1: mỗi lần thêm một đỉnh, dùng tính chất (*) cho các điểm kề của đỉnh ấy và cho các đỉnh khác trong số các đỉnh đã được đặt.
4. Tuổi của một không gian vectơ có số chiều $\aleph_0$ trên $\mathbb{F}_q$ là lớp các không gian vectơ hữu hạn chiều trên $\mathbb{F}_q$, kể cả không gian không.

:::

Với một cấu trúc đếm được $\mathfrak{M}$, tuổi của nó có đếm được lớp đẳng cấu. Thật vậy, mỗi cấu trúc thuộc tuổi ấy đẳng cấu với một cấu trúc con $\langle X \rangle$ với một tập hữu hạn $X \subseteq M$, và $M$ có đếm được tập con hữu hạn.

## Hai tính chất

::: definition def:frai-hp-jep (Tính chất di truyền và tính chất nhúng chung)
Cho $\mathcal{K}$ là một lớp như trên.

1. Lớp $\mathcal{K}$ có **tính chất di truyền** nếu mỗi cấu trúc con hữu hạn sinh của một cấu trúc thuộc $\mathcal{K}$ cũng thuộc $\mathcal{K}$.
2. Lớp $\mathcal{K}$ có **tính chất nhúng chung** nếu với mọi $\mathfrak{A}, \mathfrak{B} \in \mathcal{K}$ có một $\mathfrak{C} \in \mathcal{K}$ sao cho cả $\mathfrak{A}$ lẫn $\mathfrak{B}$ đều có một phép nhúng vào $\mathfrak{C}$.

:::

Lớp các đồ thị hữu hạn có số đỉnh chẵn có tính chất nhúng chung, nhưng không có tính chất di truyền. Lớp gồm các đồ thị hữu hạn đầy đủ và các đồ thị hữu hạn không có cạnh thì có tính chất di truyền, nhưng không có tính chất nhúng chung: không đồ thị nào thuộc lớp này chứa cả một cạnh lẫn hai đỉnh không được nối với nhau.

Để xây dựng một cấu trúc từ các mảnh, ta phải đặt một bản sao của mảnh này chồng lên mảnh kia. Chương 1 cho công cụ để làm việc đó (@prop:mstr-diagram, phần 3): nếu $h$ là một phép nhúng của $\mathfrak{A}$ vào $\mathfrak{D}$, thì có một cấu trúc $\mathfrak{D}^* \supseteq \mathfrak{A}$ cùng với một đẳng cấu $k \colon \mathfrak{D} \to \mathfrak{D}^*$ sao cho $k(h(a)) = a$ với mọi $a \in A$. Ta nói rằng ta *đổi tên* các phần tử của $\mathfrak{D}$.

::: theorem thm:frai-age (Những lớp nào là tuổi)
Cho $\mathcal{K}$ là một lớp các $\mathcal{L}$-cấu trúc hữu hạn sinh, khác rỗng, đóng đối với phép đẳng cấu và có đếm được lớp đẳng cấu. Khi đó $\mathcal{K}$ là tuổi của một cấu trúc đếm được khi và chỉ khi $\mathcal{K}$ có tính chất di truyền và tính chất nhúng chung.
:::

::: proof
*Chiều thuận.* Cho $\mathcal{K} = \operatorname{Age}(\mathfrak{M})$. Nếu $\mathfrak{A} \in \mathcal{K}$ có một phép nhúng $f$ vào $\mathfrak{M}$ và $\mathfrak{B}$ là một cấu trúc con hữu hạn sinh của $\mathfrak{A}$, thì hạn chế của $f$ là một phép nhúng của $\mathfrak{B}$ vào $\mathfrak{M}$, nên $\mathfrak{B} \in \mathcal{K}$. Về tính chất nhúng chung, cho $f \colon \mathfrak{A} \to \mathfrak{M}$ và $g \colon \mathfrak{B} \to \mathfrak{M}$ là các phép nhúng, và giả sử $\mathfrak{A}$ và $\mathfrak{B}$ lần lượt sinh bởi các tập hữu hạn $X$ và $Y$. Một phép nhúng chuyển giá trị của một hạng thức thành giá trị của chính hạng thức ấy, nên $f(A) = \langle f(X) \rangle$ và $g(B) = \langle g(Y) \rangle$. Khi đó $\mathfrak{C} = \langle f(X) \cup g(Y) \rangle$ là hữu hạn sinh, nó thuộc $\mathcal{K}$, và cả $f(A)$ lẫn $g(B)$ đều nằm trong nó.

*Chiều ngược lại.* Chọn các cấu trúc $\mathfrak{A}_0, \mathfrak{A}_1, \mathfrak{A}_2, \dots$ trong $\mathcal{K}$ sao cho mỗi cấu trúc thuộc $\mathcal{K}$ đẳng cấu với một trong các cấu trúc ấy. Nếu chỉ có hữu hạn lớp đẳng cấu, ta lặp lại một số cấu trúc. Ta xây dựng một xích $\mathfrak{C}_0 \subseteq \mathfrak{C}_1 \subseteq \cdots$ trong $\mathcal{K}$. Đặt $\mathfrak{C}_0 = \mathfrak{A}_0$. Khi đã có $\mathfrak{C}_n$, tính chất nhúng chung cho một cấu trúc $\mathfrak{D} \in \mathcal{K}$ cùng với các phép nhúng của $\mathfrak{C}_n$ và của $\mathfrak{A}_{n+1}$ vào nó. Ta đổi tên các phần tử của $\mathfrak{D}$ sao cho $\mathfrak{C}_n$ là một cấu trúc con, và gọi kết quả là $\mathfrak{C}_{n+1}$. Cấu trúc này đẳng cấu với $\mathfrak{D}$, nên nó thuộc $\mathcal{K}$.

Gọi $\mathfrak{M}$ là hợp của xích này, như trong Chương 1. Miền của $\mathfrak{M}$ là hợp của đếm được tập đếm được, nên $\mathfrak{M}$ đếm được. Mỗi $\mathfrak{A}_n$ nhúng được vào $\mathfrak{C}_n$, do đó nhúng được vào $\mathfrak{M}$. Vậy mỗi cấu trúc thuộc $\mathcal{K}$ đều thuộc $\operatorname{Age}(\mathfrak{M})$. Ngược lại, cho $\mathfrak{B}$ là một cấu trúc thuộc tuổi ấy. Cấu trúc $\mathfrak{B}$ đẳng cấu với $\langle X \rangle$ với một tập hữu hạn $X \subseteq M$. Tập $X$ nằm trong một $C_n$ nào đó. Vì $\mathfrak{C}_n$ là một cấu trúc con của $\mathfrak{M}$, nó chứa các giá trị của mọi hạng thức tại $X$, nên $\langle X \rangle$ là một cấu trúc con hữu hạn sinh của $\mathfrak{C}_n$. Theo tính chất di truyền, $\langle X \rangle \in \mathcal{K}$, và do đó $\mathfrak{B} \in \mathcal{K}$.
:::

Cấu trúc mà chứng minh này xây dựng không hề duy nhất. Với lớp các thứ tự tuyến tính hữu hạn, xích có thể cho $\mathbb{N}$, $\mathbb{Z}$ hoặc $\mathbb{Q}$, và ba tập này có cùng một tuổi. Mục 9.3 thêm một tính chất, nhờ đó có một lựa chọn tốt nhất và lựa chọn ấy là duy nhất.

::: example ex:frai-uncountable (Vì sao cần đếm được lớp đẳng cấu)
Cho $\mathcal{L}$ có các vị từ một ngôi $P_0, P_1, P_2, \dots$. Một cấu trúc có một phần tử $a$ được xác định, sai khác một đẳng cấu, bởi tập $\{i : P_i(a)\}$, và tập này có thể là một tập con bất kỳ của $\mathbb{N}$. Lớp tất cả các $\mathcal{L}$-cấu trúc hữu hạn có tính chất di truyền và tính chất nhúng chung, và các cấu trúc có một phần tử thuộc lớp này chia thành $2^{\aleph_0}$ lớp đẳng cấu. Một cấu trúc đếm được có đếm được phần tử, nên tuổi của nó chỉ có đếm được lớp đẳng cấu như vậy. Do đó lớp này không phải là tuổi của một cấu trúc đếm được nào.
:::

::: check chk:frai-age

1. Một tập đếm được với một quan hệ tương đương có đúng hai lớp, cả hai đều vô hạn, có tuổi là gì?
2. Lớp các đồ thị hữu hạn không có đỉnh nào có bậc 0 có tính chất di truyền không?
3. Vì sao cấu trúc con sinh bởi $1$ trong $(\mathbb{Z}, +, -, 0)$ là cả nhóm?

:::
