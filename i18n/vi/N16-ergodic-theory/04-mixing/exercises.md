---
title: "Bài tập"
source: content/N16-ergodic-theory/04-mixing/exercises.md
source_hash: "8c73f662"
translator: agent
reviewed_by: ""
---

::: exercise exr:wmx-doubling {level=1}
Tính $m(A \cap T^{-n}A)$ cho ánh xạ nhân đôi $T$, $A = [0, \frac12)$ và mỗi $n \ge 0$.
:::

::: exercise exr:wmx-rotation-sets {level=1}
Cho $\alpha$ là số vô tỉ. Nêu hai tập $A, B$ cho thấy trực tiếp rằng $R_\alpha$ không trộn.
:::

::: exercise exr:wmx-order-four {level=1}
Ánh xạ của xuyến ứng với ma trận có các hàng $(0, -1)$ và $(1, 0)$ có ergodic không? Nếu không, hãy tìm một hàm bất biến.
:::

::: exercise exr:wmx-three-states {level=1}
Tìm một phép dịch Markov có ba trạng thái, ergodic mà không trộn.
:::

::: exercise exr:wmx-factor {level=2}
Chứng minh rằng một nhân tử của một hệ trộn là trộn.
:::

::: exercise exr:wmx-power-mixing {level=2}
Cho $T$ là trộn. Chứng minh rằng $T^k$ là trộn với mỗi $k \ge 1$.
:::

::: exercise exr:wmx-power-weak {level=2}
Cho $k \ge 1$. Chứng minh rằng $T$ trộn yếu khi và chỉ khi $T^k$ trộn yếu. Điều tương tự có đúng cho “ergodic” không?
:::

::: exercise exr:wmx-dense-family {level=2}
Chứng minh @prop:wmx-dense-family.
:::

::: exercise exr:wmx-simple {level=2}
Cho $T$ là ergodic. Chứng minh các phần 1 và 2 của @prop:wmx-eigenvalue-group.
:::

::: exercise exr:wmx-rotation-test {level=3}
Cho $T$ là ergodic. Chứng minh rằng $T$ trộn yếu khi và chỉ khi $T \times S$ là ergodic với mỗi phép quay ergodic $S$ của đường tròn và với mỗi hệ tuần hoàn $S : y \mapsto y + 1$ trên $\{0, \dots, q - 1\}$, trong đó $q \ge 1$.
:::

::: exercise exr:wmx-doubling-orders {level=3}
Chứng minh rằng ánh xạ nhân đôi và mỗi phép dịch Bernoulli trộn bậc $k$ với mỗi $k \ge 2$.
:::

::: exercise exr:wmx-blum-hanson {level=3 source=blumhanson1960}
Cho $T$ là trộn, cho $n_1 < n_2 < \cdots$ là các số nguyên không âm và $f \in L^2$. Chứng minh rằng $\frac1N \sum_{i=1}^{N} f \circ T^{n_i} \to \int f \, d\mu$ trong $L^2$.
:::

::: exercise exr:wmx-isometry {level=3}
Cho $T$ là một phép đẳng cự của một không gian mêtric compact $X$. Cho độ đo xác suất Borel $\mu$ là ergodic đối với $T$ và dương trên mỗi tập mở khác rỗng. Chứng minh rằng $T$ không trộn yếu, trừ khi $X$ là một điểm.
:::

::: exercise exr:wmx-chacon-measure {level=3}
1. Chứng minh công thức cho $h_n$ trong @eq:wmx-heights, và chứng minh rằng tổng độ đo của mọi tầng đệm của phép biến đổi Chacon bằng một nửa độ đo của tháp đầu tiên.
2. Bắt đầu với một khoảng có độ dài $1$, cắt thành ba cột trong mỗi bước, và đặt $s_n \ge 0$ tầng đệm lên cột giữa trong bước $n = 0, 1, 2, \dots$. Với những dãy nào thì toàn không gian có độ đo hữu hạn? Điều gì xảy ra nếu số tầng đệm bằng chiều cao của tháp?
:::

::: exercise exr:wmx-halmos {level=4 source=halmos1944}
Cho $G$ là không gian các ánh xạ khả nghịch của $[0, 1)$ bảo toàn $m$, với tôpô yếu của @sec:wmx-generic.

1. Chứng minh rằng các ánh xạ trộn yếu tạo thành một giao đếm được của các tập mở.
2. Chứng minh rằng chúng trù mật. Gợi ý: xấp xỉ một ánh xạ bằng một hoán vị của các khoảng nhị phân, biến hoán vị ấy thành một chu trình, rồi dùng một tháp Rokhlin của phép biến đổi Chacon.
:::

::: exercise exr:wmx-chacon-centralizer {level=4 source=deljunco1978}
Cho $T$ là phép biến đổi Chacon, và cho $S$ là một ánh xạ của $[0, 1)$ bảo toàn $m$, với $ST = TS$ hầu khắp nơi. Chứng minh rằng $S = T^k$ hầu khắp nơi với một $k \in \mathbb{Z}$ nào đó. Gợi ý: cho $x$ đi qua tháp $n$ ba lần, và so sánh ba từ gồm các ký hiệu $0$ và $1$ mà $Sx$ đọc trong những lần này.
:::

::: exercise exr:wmx-chacon-compute {level=2 compute=true}
Tính $m(B \cap T^{-n}B)$ cho phép biến đổi Chacon và $B = [0, \frac23)$ bằng các số nguyên chính xác với mọi $n \le 2000$. So sánh các giá trị tại các chiều cao với @eq:wmx-peaks. Với bao nhiêu $n$ thì khoảng cách tới $\frac49$ lớn hơn $\frac{1}{20}$, và những $n$ này nằm ở đâu?
:::

::: exercise exr:wmx-lean {level=2 lean=true}
Chứng minh bằng Lean với Mathlib: nếu $T$ bảo toàn độ đo xác suất $\mu$ và $T \times T$ là ergodic đối với $\mu \times \mu$, thì $T$ là ergodic.
:::

## Cùng trao đổi

Một đoạn phim cho thấy sữa trong một chiếc tách được một cái máy khuấy. Sau một giờ có những sợi trắng mảnh ở khắp nơi, và dưới kính hiển vi sữa vẫn tách rời khỏi cà phê. Đây có phải là tính trộn theo nghĩa của chương này không? Kích thước của chiếc thìa có liên quan gì đến điều đó?
