---
title: Tính đơn
source: content/A3-groups/06-symmetric-alternating/06-alt-simplicity.md
source_hash: "4b871450"
translator: agent
reviewed_by: ""
---

Một nhóm con chuẩn tắc $N$ của $G$ cắt $G$ thành các nhóm nhỏ hơn $N$ và $G/N$. Các nhóm không có cách cắt như vậy là những viên gạch xây nên mọi nhóm hữu hạn, theo một nghĩa mà Chương 9 làm cho chính xác. Mục này chứng minh rằng $A_n$ là một trong số đó với $n \geq 5$.

::: definition def:alt-simple-group (Nhóm đơn)
Một nhóm $G \neq \{e\}$ là **đơn** nếu các nhóm con chuẩn tắc duy nhất của nó là $\{e\}$ và $G$.
:::

::: lean def:alt-simple-group
:::

Một nhóm có cấp nguyên tố là đơn, vì theo định lý Lagrange các nhóm con duy nhất của nó là $\{e\}$ và toàn bộ nhóm. Ngược lại, trong một nhóm abel mọi nhóm con đều chuẩn tắc. Vậy một nhóm đơn abel không có nhóm con nào ngoài $\{e\}$ và chính nó, và nó là nhóm cyclic cấp nguyên tố. Các nhóm $A_2 = \{e\}$, $A_3$ và $A_4$ không phải là phản ví dụ cho định lý dưới đây: $A_2$ tầm thường, $A_3$ là nhóm cyclic cấp 3 và đơn, và $A_4$ có nhóm con chuẩn tắc $V$ cấp 4 (@ex:alt-classes-a4).

## Nhóm $A_5$

Một nhóm con chuẩn tắc là một hợp của các lớp liên hợp: nếu $x \in N$, thì $gxg^{-1} \in N$ với mọi $g$. Điều này cho một chứng minh nhanh với $A_5$.

::: theorem thm:alt-a5-simple ($A_5$ là đơn)
Nhóm thay phiên $A_5$ cấp 60 là đơn.
:::

::: proof
Cho $N$ là một nhóm con chuẩn tắc của $A_5$. Nó là một hợp của các lớp của $A_5$, và nó chứa lớp $\{e\}$. Theo @eq:alt-a5-classes, $|N|$ bằng 1 cộng với tổng của một số trong các số $15$, $20$, $12$, $12$. Các tổng có thể có là
$$ 1,\ 13,\ 16,\ 21,\ 25,\ 28,\ 33,\ 36,\ 40,\ 45,\ 48,\ 60 . $$
Theo định lý Lagrange, $|N|$ chia hết 60. Các ước của 60 là $1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60$. Hai danh sách chỉ có chung $1$ và $60$ (@fig:alt-a5-class-sums). Vậy $N = \{e\}$ hoặc $N = A_5$.
:::

::: lean thm:alt-a5-simple
:::

::: figure fig:alt-a5-class-sums {fig=a3-alt-a5-class-sums width=1.0}
Cấp của một nhóm con chuẩn tắc của $A_5$. Phía trên đường kẻ: các ước của 60. Phía dưới đường kẻ: các tổng của $1$ với một số cỡ lớp trong $15, 20, 12, 12$. Chỉ có $1$ và $60$ nằm ở cả hai hàng.
:::

Nhóm các phép quay $I$ của khối hai mươi mặt đều là đơn theo cùng cách đếm. Khối hai mươi mặt đều có 12 đỉnh, 30 cạnh và 20 mặt, và $I$ đưa bất kỳ đỉnh nào tới bất kỳ đỉnh nào. Nhóm con ổn định của một đỉnh là nhóm gồm 5 phép quay quanh trục đi qua đỉnh đó, nên $|I| = 12 \cdot 5 = 60$ theo @thm:act-orbit-stabilizer. @fig:alt-icosahedron-classes phân loại 59 phép quay khác phép đồng nhất theo trục của chúng. Có 6 trục đi qua hai đỉnh đối diện, 10 trục đi qua tâm của hai mặt đối diện và 15 trục đi qua trung điểm của hai cạnh đối diện.

::: figure fig:alt-icosahedron-classes {fig=a3-alt-icosahedron-classes width=1.0}
Các phép quay của khối hai mươi mặt đều. Bên trái: một trục của mỗi loại, đi qua hai đỉnh đối diện (cấp 5), đi qua tâm của hai mặt đối diện (cấp 3) và đi qua trung điểm của hai cạnh đối diện (cấp 2). Bên phải: 60 phép quay theo loại, $1 + 15 + 20 + 12 + 12 = 60$.
:::

Nếu $r$ là phép quay một góc $\theta$ quanh một trục, và $g \in I$, thì $grg^{-1}$ là phép quay một góc $\theta$ quanh trục nhận được khi áp dụng $g$ vào trục đó, với hướng được mang theo. Là một ma trận, $grg^{-1}$ đồng dạng với $r$, nên nó có cùng vết $1 + 2\cos\theta$. Vậy các lớp của $I$ như sau.

1. Phép đồng nhất.
2. 15 phép quay nửa vòng quanh các trục qua cạnh. $I$ đưa bất kỳ cạnh nào tới bất kỳ cạnh nào, nên chúng liên hợp với nhau.
3. 20 phép quay một phần ba vòng quanh các trục qua mặt. Phép quay một góc $2\pi/3$ quanh một hướng của trục là phép quay một góc $-2\pi/3$ quanh hướng kia. $I$ đưa bất kỳ mặt nào tới bất kỳ mặt nào, nên 20 phép quay này liên hợp với nhau.
4. 12 phép quay một góc $\pm 2\pi/5$ quanh các trục qua đỉnh, liên hợp với nhau theo cùng lập luận với các đỉnh.
5. 12 phép quay một góc $\pm 4\pi/5$. Vết $1 + 2\cos(4\pi/5)$ của chúng khác với vết $1 + 2\cos(2\pi/5)$ của lớp trước, nên hai lớp này khác nhau.

Các cỡ là $1, 15, 20, 12, 12$, đúng là các cỡ của @eq:alt-a5-classes, và chứng minh của @thm:alt-a5-simple áp dụng nguyên văn. Thực ra $I \cong A_5$ (@exr:alt-icosahedron-a5).

## Các nhóm $A_n$ với $n \geq 5$

Với $n$ lớn hơn, cỡ các lớp ít hữu ích hơn, và thay vào đó ta lập luận với các 3-chu trình. Bước đầu tiên là chỉ ra rằng mọi 3-chu trình đều liên hợp với nhau trong $A_n$.

::: lemma lem:alt-three-cycles-conjugate (Các 3-chu trình liên hợp với nhau)
Cho $n \geq 5$. Hai 3-chu trình bất kỳ liên hợp với nhau trong $A_n$.
:::

::: proof
Cho $\tau$ và $\rho$ là các 3-chu trình. Theo @thm:alt-conjugacy có $\sigma \in S_n$ với $\sigma\tau\sigma^{-1} = \rho$. Nếu $\sigma$ chẵn, ta xong. Nếu $\sigma$ lẻ, chọn hai điểm $d, e$ nằm ngoài giá của $\tau$; điều này làm được vì $n \geq 5$. Chuyển vị $(d\ e)$ giao hoán với $\tau$, nên $\sigma' = \sigma(d\ e)$ chẵn và $\sigma'\tau\sigma'^{-1} = \sigma\tau\sigma^{-1} = \rho$.
:::

::: lean lem:alt-three-cycles-conjugate
:::

::: theorem thm:alt-an-simple ($A_n$ là đơn)
Với $n \geq 5$, nhóm thay phiên $A_n$ là đơn.
:::

::: proof
Cho $N \neq \{e\}$ là một nhóm con chuẩn tắc của $A_n$. Ta chỉ ra rằng $N$ chứa một 3-chu trình. Khi đó $N$ chứa mọi 3-chu trình theo @lem:alt-three-cycles-conjugate, và $N = A_n$ theo @prop:alt-three-cycles-generate.

Ta dùng một công cụ. Nếu $\sigma \in N$ và $\rho \in A_n$, thì $\rho\sigma\rho^{-1} \in N$, nên hoán tử $\rho\sigma\rho^{-1}\sigma^{-1}$ nằm trong $N$. Chọn $\sigma \neq e$ trong $N$, và đánh số các điểm sao cho các chu trình của $\sigma$ bắt đầu bằng $1, 2, 3, \dots$, chu trình dài nhất trước. Mỗi trường hợp dưới đây theo dõi các điểm từ phải sang trái.

1. *Một chu trình có độ dài ít nhất 4.* Khi đó $\sigma = (1\ 2\ 3\ 4\ \dots)\cdots$. Với $\rho = (1\ 2\ 3)$, hoán tử là $\rho\sigma\rho^{-1}\sigma^{-1} = (1\ 2\ 4)$, một 3-chu trình.
2. *Ít nhất hai chu trình độ dài 3, và không có chu trình nào dài hơn.* Khi đó $\sigma = (1\ 2\ 3)(4\ 5\ 6)\cdots$. Với $\rho = (1\ 2\ 4)$, hoán tử là 5-chu trình $(1\ 2\ 5\ 3\ 4)$. Nó nằm trong $N$, và áp dụng trường hợp 1 cho nó ta được một 3-chu trình.
3. *Một chu trình độ dài 3, và các chu trình khác có độ dài tối đa 2.* Khi đó $\sigma = (1\ 2\ 3)\tau$, trong đó $\tau$ là một tích các chuyển vị rời nhau giao hoán với $(1\ 2\ 3)$. Vì $\tau^2 = e$, ta được $\sigma^2 = (1\ 2\ 3)^2 = (1\ 3\ 2)$, một 3-chu trình.
4. *Chỉ có các chu trình độ dài 2.* Vì $\sigma$ chẵn, nó có ít nhất hai chu trình như vậy: $\sigma = (1\ 2)(3\ 4)\cdots$. Với $\rho = (1\ 2\ 3)$, hoán tử là $\xi = (1\ 3)(2\ 4)$. Với $\eta = (1\ 3\ 5)$, điều này cần $n \geq 5$, hoán tử $\eta\xi\eta^{-1}\xi^{-1}$ là $(1\ 5\ 3)$.

Trong mọi trường hợp $N$ chứa một 3-chu trình.
:::

::: lean thm:alt-an-simple
:::

Các trường hợp 1 và 4 là những phép tính ngắn. Trong trường hợp 1, viết $\sigma = (1\ 2\ 3\ 4\ a_5 \dots a_k)\tau$, trong đó các chu trình khác $\tau$ không chứa các điểm $1, 2, 3, 4$. Khi đó $\rho\sigma\rho^{-1} = (2\ 3\ 1\ 4\ a_5 \dots a_k)\tau$ theo @eq:alt-relabel, và tích với $\sigma^{-1}$ giữ cố định mọi điểm trừ $1, 2, 4$. @exr:alt-compute yêu cầu bạn kiểm tra cả bốn trường hợp bằng một chương trình.

Định lý này cũng cho ta các nhóm con chuẩn tắc của $S_n$.

::: corollary cor:alt-normal-sn (Các nhóm con chuẩn tắc của $S_n$)
Với $n \geq 5$, các nhóm con chuẩn tắc duy nhất của $S_n$ là $\{e\}$, $A_n$ và $S_n$.
:::

::: proof
Cho $N$ chuẩn tắc trong $S_n$. Khi đó $N \cap A_n$ chuẩn tắc trong $A_n$, nên nó là $\{e\}$ hoặc $A_n$. Nếu $N \cap A_n = A_n$, thì $A_n \subseteq N$, và vì $A_n$ có chỉ số 2, $N = A_n$ hoặc $N = S_n$.

Nếu $N \cap A_n = \{e\}$, dấu là đơn ánh trên $N$, nên $|N| \leq 2$. Giả sử $N = \{e, t\}$. Khi đó lớp của $t$ là $\{t\}$, nên $t$ nằm trong tâm của $S_n$. Nhưng tâm của $S_n$ tầm thường với $n \geq 3$. Nếu $\sigma \neq e$, chọn $a$ với $b = \sigma(a) \neq a$, và một điểm thứ ba $c \neq a, b$. Khi đó $(b\ c)\sigma(b\ c)^{-1}$ gửi $a$ tới $c$, theo @eq:alt-relabel, nên nó không phải là $\sigma$. Vậy $N = \{e\}$.
:::

::: lean cor:alt-normal-sn
:::

::: check chk:alt-simplicity
1. Vì sao một nhóm con chuẩn tắc cấp 20 của $A_5$ là không thể có?
2. Cho $N$ chuẩn tắc trong $A_6$ và chứa $(1\ 2)(3\ 4)$. Trường hợp 4 của chứng minh cho ra 3-chu trình nào?
3. $S_4$ có phải là phản ví dụ cho @cor:alt-normal-sn không? Hãy nêu một nhóm con chuẩn tắc của $S_4$ khác $\{e\}$, $A_4$ và $S_4$.
:::
