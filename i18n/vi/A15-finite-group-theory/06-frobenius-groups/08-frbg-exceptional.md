---
title: "Đặc trưng ngoại lệ và cấp lẻ"
source: content/A15-finite-group-theory/06-frobenius-groups/08-frbg-exceptional.md
source_hash: "abd44ec6"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:frbg-frobenius-wielandt cảm sinh một hàm lớp bằng 0 tại phần tử 1 và kiểm soát tốt được kết quả. Cùng ý tưởng ấy có tác dụng với những nhóm con khác. Nó đã trở thành một trong những công cụ chính trong việc nghiên cứu các nhóm đơn.

## Cảm sinh mà không mất mát

::: definition def:frbg-ti (Nhóm con giao tầm thường) {lean="none: không có trong Mathlib dưới dạng một định nghĩa"}
Một nhóm con $A$ của một nhóm $G$ là một **nhóm con giao tầm thường**, hay nhóm con TI, nếu $A \cap gAg^{-1} = 1$ với mọi $g \in G$ không nằm trong $N_G(A)$.
:::

Mỗi nhóm con chuẩn tắc là một nhóm con TI, vì khi đó không còn $g$ nào. Một nhóm con có cấp nguyên tố cũng là một nhóm con TI. Một phần bù Frobenius $H$ là một nhóm con TI với $N_G(H) = H$.

Cho $A$ là một nhóm con TI của một nhóm hữu hạn $G$, và cho $L = N_G(A)$ và $A^\# = A \setminus \{1\}$. Ta xét các hàm lớp của $L$ bằng 0 ở ngoài $A^\#$. Định lý tiếp theo nói rằng phép cảm sinh lên $G$ không làm thay đổi giá trị của chúng trên $A^\#$, và cũng không làm thay đổi tích trong của chúng.

::: theorem thm:frbg-isometry (Phép đẳng cự) {lean="none: các đặc trưng cảm sinh không có trong Mathlib dưới dạng này"}
Cho $A$ là một nhóm con giao tầm thường của một nhóm hữu hạn $G$ và $L = N_G(A)$. Cho $\alpha$ và $\beta$ là các hàm lớp của $L$ bằng 0 ở ngoài $A^\#$.

1. $\operatorname{Ind}_L^G\alpha$ bằng $\alpha$ trên $A^\#$. Nó bằng 0 tại mỗi phần tử của $G$ không liên hợp với phần tử nào của $A^\#$.
2. $\langle \operatorname{Ind}_L^G\alpha, \operatorname{Ind}_L^G\beta \rangle_G = \langle \alpha, \beta \rangle_L$.
:::

::: proof
*Phần 1.* Theo @def:indr-induced-character, giá trị của $\operatorname{Ind}_L^G\alpha$ tại $g$ là tổng của mọi $\alpha(x^{-1}gx)$ với $x \in G$ và $x^{-1}gx \in L$, chia cho $|L|$. Chỉ các $x$ với $x^{-1}gx \in A^\#$ mới đóng góp. Nếu $g$ không liên hợp với phần tử nào của $A^\#$, không có $x$ nào như thế, và giá trị là 0. Bây giờ cho $g \in A^\#$ và $x^{-1}gx \in A^\#$. Khi đó $g$ nằm trong $A \cap xAx^{-1}$, và $g \ne 1$. Vì $A$ là một nhóm con TI, ta có $x \in L$. Mọi số hạng với $x \in L$ có cùng giá trị $\alpha(g)$, vì $\alpha$ là một hàm lớp của $L$. Có $|L|$ số hạng như thế, nên giá trị là $\alpha(g)$.

*Phần 2.* Theo @thm:indr-frobenius-reciprocity, vế trái là $\langle \alpha, \operatorname{Res}_L^G\operatorname{Ind}_L^G\beta \rangle_L$. Trong tích trong này, chỉ các phần tử của $A^\#$ đóng góp, vì $\alpha$ bằng 0 ở mọi nơi khác. Trên $A^\#$, ta có $\operatorname{Ind}_L^G\beta = \beta$ theo Phần 1. Vậy tích trong là $\langle \alpha, \beta \rangle_L$.
:::

Làm sao để có các hàm lớp bằng 0 ở ngoài $A^\#$? Lấy hai đặc trưng bất khả quy của $L$ bằng nhau ở ngoài $A^\#$. Hiệu của chúng có tính chất này. Nó có chuẩn 2, tức là tích trong của nó với chính nó bằng 2.

::: proposition prop:frbg-exceptional (Các đặc trưng ngoại lệ) {lean="none: không có trong Mathlib"}
Cho $A$ là một nhóm con TI của một nhóm hữu hạn $G$ và $L = N_G(A)$. Cho $\chi_1, \dots, \chi_n$ với $n \ge 2$ là các đặc trưng bất khả quy khác nhau của $L$, bằng nhau ở ngoài $A^\#$. Khi đó có các đặc trưng bất khả quy khác nhau $\Theta_1, \dots, \Theta_n$ của $G$ và một dấu $\varepsilon \in \{1, -1\}$ với
$$
\operatorname{Ind}_L^G(\chi_i - \chi_j) = \varepsilon(\Theta_i - \Theta_j) \quad \text{với mọi } i, j .
$$
Mọi $\Theta_i$ có cùng bậc, và chúng bằng nhau tại mỗi phần tử của $G$ không liên hợp với phần tử nào của $A^\#$. Với $a \in A^\#$, số $\Theta_i(a) - \varepsilon\chi_i(a)$ là như nhau với mọi $i$.
:::

Các đặc trưng $\Theta_1, \dots, \Theta_n$ là **các đặc trưng ngoại lệ** của $G$ ứng với $\chi_1, \dots, \chi_n$.

::: proof
Đặt $\delta_i = \operatorname{Ind}_L^G(\chi_1 - \chi_i)$ với $i \ge 2$. Đây là một hiệu của các đặc trưng, nên nó là một tổng các đặc trưng bất khả quy của $G$ với hệ số nguyên. Theo @thm:frbg-isometry, $\langle \delta_i, \delta_i \rangle = 2$, và $\langle \delta_i, \delta_j \rangle = 1$ với $i \ne j$. Do đó $\delta_i$ là một tổng của hai đặc trưng bất khả quy khác nhau với các hệ số 1 hoặc $-1$. Ngoài ra $\delta_i(1) = 0$ theo Phần 1 của định lý. Các bậc là số dương, nên một hệ số là 1 và hệ số kia là $-1$.

*Trường hợp $n = 2$.* Viết $\delta_2 = \Theta_1 - \Theta_2$, với $\varepsilon = 1$.

*Trường hợp $n \ge 3$.* Cả $\delta_2$ và $\delta_3$ có dạng $\Phi - \Phi'$. Vì $\langle \delta_2, \delta_3 \rangle = 1$, chúng có đúng một đặc trưng bất khả quy chung, và đặc trưng này có cùng hệ số $\varepsilon$ trong cả hai. Gọi nó là $\Theta_1$. Khi đó $\delta_2 = \varepsilon(\Theta_1 - \Theta_2)$ và $\delta_3 = \varepsilon(\Theta_1 - \Theta_3)$ với $\Theta_2 \ne \Theta_3$. Cho $i \ge 4$. Nếu $\Theta_1$ không xuất hiện trong $\delta_i$, thì cả $\Theta_2$ và $\Theta_3$ xuất hiện với hệ số $-\varepsilon$, vì $\langle \delta_i, \delta_2 \rangle = \langle \delta_i, \delta_3 \rangle = 1$. Nhưng hai hệ số của $\delta_i$ có dấu khác nhau. Vậy $\Theta_1$ xuất hiện trong $\delta_i$. Hệ số của nó là $\varepsilon$, vì nếu không thì $\langle \delta_i, \delta_2 \rangle \le 0$. Do đó $\delta_i = \varepsilon(\Theta_1 - \Theta_i)$. Các $\Theta_i$ khác nhau, vì $\langle \delta_i, \delta_j \rangle = 1$ với $i \ne j$.

Với mọi $i, j$, ta có $\operatorname{Ind}_L^G(\chi_i - \chi_j) = \delta_j - \delta_i = \varepsilon(\Theta_i - \Theta_j)$, trong đó $\delta_1 = 0$. Hai khẳng định cuối suy ra từ Phần 1 của @thm:frbg-isometry. Ví dụ, $\varepsilon(\Theta_i - \Theta_j) = \chi_i - \chi_j$ trên $A^\#$.
:::

::: example ex:frbg-isometry-a5 (Chuẩn hóa tử của một 5-nhóm con Sylow trong A5)
Cho $G = A_5$ và $A = \langle r \rangle$ với $r = (1\ 2\ 3\ 4\ 5)$. Cấp của $A$ là số nguyên tố, nên $A$ là một nhóm con TI. Chuẩn hóa tử $L$ của nó là một nhóm nhị diện $D_5$ cấp 10. Nhóm này có hai đặc trưng bậc 1, đó là $1_L$ và đặc trưng dấu $\lambda$, bằng $-1$ trên các phép phản xạ. Nó có hai đặc trưng bất khả quy $\chi_1, \chi_2$ bậc 2. Chúng bằng 0 trên các phép phản xạ. Đặt $\varphi = (1 + \sqrt5)/2$. Khi đó
$$
\chi_1(r) = \varphi - 1, \quad \chi_1(r^2) = -\varphi, \quad \chi_2(r) = -\varphi, \quad \chi_2(r^2) = \varphi - 1 .
$$

@fig:frbg-isometry cho thấy hai hàm lớp của $L$ và kết quả của phép cảm sinh từ chúng.

*Hàm lớp thứ nhất.* Cho $\alpha = \chi_1 - \chi_2$. Nó bằng $\sqrt5$ tại $r^{\pm 1}$, bằng $-\sqrt5$ tại $r^{\pm 2}$, và bằng 0 ở mọi nơi khác. Vậy $\operatorname{Ind}_L^G\alpha$ bằng $\sqrt5$ trên lớp của $r$, bằng $-\sqrt5$ trên lớp của $r^2$, và bằng 0 trên các lớp khác. Bảng của @thm:ctab-a5 có hai đặc trưng bậc 3. Cho $\Theta_1$ là đặc trưng có $\Theta_1(r) = \varphi$, và $\Theta_2$ là đặc trưng có $\Theta_2(r) = 1 - \varphi$. Khi đó $\operatorname{Ind}_L^G\alpha = \Theta_1 - \Theta_2$. Đó là các đặc trưng ngoại lệ, với $\varepsilon = 1$. Hơn nữa $\Theta_1(r) - \chi_1(r) = 1 = \Theta_2(r) - \chi_2(r)$, như mệnh đề đã nói.

*Hàm lớp thứ hai.* Cho $\beta = 1_L + \lambda - \chi_1$. Tại 1, nó bằng $1 + 1 - 2 = 0$, và trên các phép phản xạ, nó bằng $1 - 1 - 0 = 0$. Giá trị của nó tại $r^{\pm 1}$ là $3 - \varphi$ và tại $r^{\pm 2}$ là $2 + \varphi$. Chuẩn của $\beta$ là 3, nên $\operatorname{Ind}_L^G\beta$ là một tổng có dấu của ba đặc trưng bất khả quy. Từ bảng đặc trưng ta tìm được $\operatorname{Ind}_L^G\beta = 1_G + \Theta_2 - \chi_4$, trong đó $\chi_4$ có bậc 4. Tại 1, giá trị này là $1 + 3 - 4 = 0$.
:::

::: figure fig:frbg-isometry {fig=a15-frbg-isometry width=0.95}
Hai hàm lớp $\alpha$ và $\beta$ của $D_5$ (bên trái) và các hàm lớp của $A_5$ được cảm sinh từ chúng (bên phải). Các cột cho thấy giá trị trên các lớp liên hợp, và các số bên dưới cho biết cỡ của các lớp. Giá trị trên hai lớp gồm các phép quay khác 1 không thay đổi. Mọi giá trị khác bằng 0.
:::

Ví dụ này cho thấy phương pháp hoạt động ra sao với một nhóm chưa biết. Giả sử ta chỉ biết $L$. Khi đó ta biết tích trong của các hàm cảm sinh. Điều này chỉ để lại ít khả năng cho các đặc trưng bất khả quy của $G$ xuất hiện trong chúng, và cho các dấu của chúng. Mỗi khả năng cho các phương trình giữa các bậc, dù ta không biết $G$. Trong @exr:frbg-self-centralizing, bạn sẽ tìm các phương trình này cho các nhóm đơn có một nhóm con $L$ như thế với cấp 10.

## Ba định lý

Ta phát biểu ba định lý mà chứng minh của chúng dùng các đặc trưng ngoại lệ. Ta không chứng minh chúng ở đây, và không có chứng minh nào trong chương này phụ thuộc vào chúng.

*Các nhóm có các tâm hóa tử abel.* Năm 1957, Suzuki chứng minh rằng một nhóm đơn hữu hạn không abel $G$ phải có cấp chẵn nếu $C_G(x)$ là abel với mỗi $x \ne 1$ [@suzuki1957].

*Các nhóm con Sylow quaternion.* Năm 1959, Brauer và Suzuki chứng minh rằng một nhóm hữu hạn có một 2-nhóm con Sylow là nhóm quaternion suy rộng thì không đơn [@brauersuzuki1959]. Chính xác hơn, cho $K$ là nhóm con chuẩn tắc lớn nhất có cấp lẻ của nó. Khi đó tâm của $G/K$ có cấp 2.

*Cấp lẻ.* **Định lý cấp lẻ** của Feit và Thompson nói rằng mọi nhóm hữu hạn cấp lẻ đều giải được [@feitthompson1963]. Bài báo dài 255 trang. Một máy tính đã kiểm tra một chứng minh hình thức [@gonthier2013]. Chương 11 giải thích vị trí của định lý này trong sự phân loại các nhóm đơn hữu hạn.

## Phác thảo chứng minh của Suzuki

Làm sao chứng minh được rằng không có nhóm nào thuộc một loại nào đó? Chứng minh của định lý thứ nhất cho thấy kế hoạch mà sau này Feit và Thompson theo đuổi ở một quy mô lớn hơn nhiều. Giả sử $G$ là một nhóm đơn không abel cấp lẻ, và $C_G(x)$ là abel với mỗi $x \ne 1$.

*Các nhóm con địa phương.* Vì mỗi $C_G(y)$ là abel, tính giao hoán là một quan hệ tương đương trên $G \setminus \{1\}$. Vậy các nhóm con abel tối đại khác nhau giao nhau tại 1, và cùng nhau chúng là một phân hoạch của $G$. Cho $A$ là một trong số đó và $L = N_G(A)$. Khi đó $C_G(a) = A$ với mọi $a \in A^\#$. Một lập luận bằng phép chuyển cho thấy $L \ne A$. Vậy $L$ là một nhóm Frobenius với hạt nhân $A$.

*Các đặc trưng.* Cho $e = |L : A|$. Nhóm $L$ có $(|A| - 1)/e$ đặc trưng bất khả quy bậc $e$ bằng 0 ở ngoài $A$. Vì $|L|$ lẻ, có ít nhất hai đặc trưng như thế. Vậy @prop:frbg-exceptional cho một họ các đặc trưng ngoại lệ của $G$ ứng với mỗi lớp liên hợp các nhóm con abel tối đại.

*Mâu thuẫn.* Người ta chứng minh rằng các họ này không có đặc trưng nào chung. Cùng với $1_G$, chúng là mọi đặc trưng bất khả quy của $G$. Với cấp lẻ, tổng các bình phương của các bậc của chúng không khớp với cỡ của các phần trong phân hoạch. Về phép tính, xin xem [@suzuki1957].

Trong định lý cấp lẻ, các tâm hóa tử không nhất thiết là abel, và việc nghiên cứu các nhóm con tối đại chiếm phần lớn bài báo.

::: check chk:frbg-exceptional
1. Những nhóm con nào trong các nhóm con sau của $S_4$ là nhóm con TI: $\langle (1\ 2\ 3) \rangle$, $V_4$, một 2-nhóm con Sylow?
2. Trong @ex:frbg-isometry-a5, tìm $\operatorname{Ind}_L^G(1_L + \lambda - \chi_2)$.
3. Với $L = D_5$ trong $A_5$, tính bậc của $\operatorname{Ind}_L^G 1_L$. Chứng minh rằng chuẩn của đặc trưng này khác 1. Giả thiết nào của @thm:frbg-isometry không được thỏa mãn?
:::
