---
title: Tô màu Tait và định lý bốn màu
source: content/D3-graph-theory/06-edge-coloring/06-ecol-tait.md
source_hash: "a5f5efca"
translator: agent
reviewed_by: ""
---

Năm 1880, P. G. Tait biến bài toán bốn màu thành một bài toán về tô màu cạnh [@tait1880]. Ý tưởng của ông dùng các màu được viết dưới dạng cặp bit.

::: definition def:ecol-tait-coloring (Tô màu Tait)
Một **tô màu Tait** của một đồ thị bậc ba là một cách tô màu cạnh bằng ba màu.
:::

::: lean def:ecol-tait-coloring
:::

Một đồ thị bậc ba có một tô màu Tait khi và chỉ khi nó thuộc lớp một. Vậy các snark của @sec:ecol-classes là các đồ thị bậc ba không có cầu và không có tô màu Tait.

## Màu là cặp bit

Ta dùng bốn cặp $00, 01, 10, 11$ làm màu, và cộng chúng theo từng bit modulo 2. Ví dụ $01 + 11 = 10$. Với phép cộng này bốn cặp tạo thành [nhóm bốn Klein]{.idx}. Ta chỉ cần ba sự kiện.

1. $a + a = 00$ với mọi cặp $a$, nên $a + b = 00$ chỉ khi $a = b$.
2. Ba cặp khác $00$ có tổng là $01 + 10 + 11 = 00$.
3. Nếu $a$, $b$ và $c$ là ba cặp khác nhau, thì $a + b$, $b + c$ và $c + a$ là ba cặp khác nhau và khác $00$. Thật vậy, $a + b = b + c$ sẽ cho $a = c$.

Vậy ba cặp khác $00$ có thể dùng làm ba màu của một tô màu Tait, và bốn cặp làm bốn màu của một bản đồ.

## Định lý Tait

Ta dùng một số sự kiện về đồ thị phẳng đã vẽ từ Chương 12. Trong một đồ thị phẳng đã vẽ, một cạnh nằm trên một chu trình có hai mặt khác nhau ở hai bên, theo định lý đường cong Jordan (@thm:col-jordan), còn một cầu có cùng một mặt ở cả hai bên. Mọi đồ thị phẳng đã vẽ đơn có ít nhất ba đỉnh đều là một đồ thị con bao trùm của một đồ thị tam giác phân phẳng, tức một đồ thị phẳng đã vẽ đơn trong đó mọi mặt được bao bởi một tam giác. Đồ thị đối ngẫu của một đồ thị phẳng đã vẽ có một đỉnh trong mỗi mặt và một cạnh cắt ngang mỗi cạnh, và nó là một đa đồ thị phẳng đã vẽ. Đồ thị đối ngẫu của một đồ thị tam giác phân có ít nhất bốn đỉnh là đồ thị bậc ba và không có cầu.

::: theorem thm:ecol-tait (Định lý Tait) {lean="none: needs plane graphs and the four color theorem, which Mathlib does not have"}
Định lý bốn màu đúng khi và chỉ khi mọi đồ thị phẳng đã vẽ bậc ba không có cầu đều có một tô màu Tait.
:::

::: proof
Giả sử định lý bốn màu đúng, và cho $G$ là một đồ thị phẳng đã vẽ bậc ba không có cầu. Hai mặt của $G$ là *kề nhau* nếu chúng có chung một cạnh. Đồ thị đối ngẫu của $G$ là một đa đồ thị phẳng đã vẽ có các đỉnh là các mặt của $G$, và hai mặt kề nhau khi đồ thị đối ngẫu có một cạnh giữa chúng. Nó không có khuyên, vì một cạnh của $G$ không phải cầu có hai mặt khác nhau ở hai bên. Theo định lý bốn màu, các mặt của $G$ nhận các màu trong $\{00, 01, 10, 11\}$, với các màu khác nhau trên các mặt kề nhau. Gán cho mỗi cạnh tổng các màu của hai mặt ở hai bên nó. Tổng này khác $00$ theo sự kiện 1. Tại một đỉnh $x$ có ba cạnh gặp nhau, và ba mặt $A$, $B$ và $C$ nằm quanh $x$. Hai mặt bất kỳ trong số đó có chung một trong ba cạnh, nên các màu $a$, $b$ và $c$ của chúng khác nhau. Ba cạnh nhận $a + b$, $b + c$ và $c + a$, khác nhau theo sự kiện 3. Vậy đây là một tô màu Tait.

Ngược lại, giả sử mọi đồ thị phẳng đã vẽ bậc ba không có cầu đều có một tô màu Tait, và cho $H$ là một đồ thị phẳng. Ta có thể giả sử $H$ đơn, đã được vẽ trên mặt phẳng và có ít nhất bốn đỉnh. Thêm cạnh cho tới khi $H$ thành một đồ thị tam giác phân $T$. Một cách tô màu của $T$ cũng là một cách tô màu của $H$. Đồ thị đối ngẫu $G$ của $T$ là đồ thị bậc ba và không có cầu, nên nó có một tô màu Tait bằng các màu $01$, $10$ và $11$. Các đỉnh của $T$ là các mặt của $G$, và hai đỉnh của $T$ kề nhau đúng khi các mặt tương ứng có chung một cạnh của $G$.

Các cạnh của $G$ có màu với bit thứ nhất bằng 1, tức các màu $10$ và $11$, tạo thành một đồ thị con $G_1$ trong đó mỗi đỉnh có bậc 2. Vậy $G_1$ là hợp của các chu trình rời nhau, và mỗi chu trình là một đường cong đóng trong mặt phẳng. Tương tự, các màu $01$ và $11$, với bit thứ hai bằng 1, cho một hợp $G_2$ của các chu trình rời nhau. Với một mặt $f$ của $G$, cho $b_1(f)$ là số chu trình của $G_1$ chứa $f$ ở bên trong, lấy modulo 2, và định nghĩa $b_2(f)$ từ $G_2$ theo cùng cách. Tô $f$ bằng màu $b_1(f) b_2(f)$.

Cho $f$ và $f'$ có chung một cạnh $e$. Vẽ một đường cong ngắn từ một điểm của $f$ tới một điểm của $f'$, cắt $e$ một lần và không gặp phần nào khác của $G$. Một chu trình không chứa $e$ không gặp đường cong này, nên $f$ và $f'$ nằm cùng một phía của nó. Một chu trình chứa $e$ gặp đường cong đúng một lần, nên $f$ và $f'$ nằm ở hai phía khác nhau của nó. Cạnh $e$ nằm trên một chu trình của $G_1$ nếu bit thứ nhất của màu của nó là 1, và không nằm trên chu trình nào nếu ngược lại, và tương tự với $G_2$. Màu của $e$ khác $00$, nên ít nhất một trong $b_1$ và $b_2$ thay đổi, và $f$ và $f'$ nhận các màu khác nhau. Đây là một cách tô màu $T$ bằng bốn màu.
:::

@fig:ecol-tait cho thấy nửa đầu của chứng minh trên lăng trụ.

::: figure fig:ecol-tait {fig=d3-ecol-tait width=0.45}
Lăng trụ, một đồ thị phẳng đã vẽ bậc ba không có cầu. Các mặt của nó mang các cặp bit, với các cặp khác nhau trên các mặt có chung một cạnh. Mỗi cạnh mang tổng của các cặp ở hai bên nó: $01$ nét liền, $10$ nét đứt, $11$ nét chấm. Ba màu gặp nhau tại mọi đỉnh.
:::

Chứng minh này áp dụng cho từng đồ thị riêng lẻ. Nếu một đồ thị phẳng đã vẽ bậc ba không có cầu có một tô màu Tait, thì các mặt của nó có một cách tô bằng bốn màu, và ngược lại. Vậy định lý bốn màu, mà K. Appel và W. Haken chứng minh năm 1976 bằng máy tính [@appel1977], nói rằng không snark nào là phẳng. Mọi chứng minh đã biết, kể cả chứng minh ngắn hơn của N. Robertson, D. Sanders, P. Seymour và R. Thomas [@robertson1997], đều là chứng minh định lý bốn màu ở dạng này hoặc một dạng gần với nó. Không chứng minh nào trực tiếp chỉ ra rằng các đồ thị phẳng đã vẽ bậc ba không có cầu có tô màu Tait.

Tait nghĩ rằng định lý của ông sẽ cho một chứng minh ngắn. Ông phỏng đoán rằng mọi đồ thị phẳng bậc ba 3-liên thông đều có một chu trình Hamilton, và một chu trình Hamilton cho ngay một tô màu Tait (@exr:ecol-hamiltonian-tait). Năm 1946, W. T. Tutte tìm ra một phản ví dụ với 46 đỉnh [@tutte1946], như Chương 4 đã kể.

::: check chk:ecol-tait
1. Tính $10 + 11$, và kiểm tra sự kiện 2 bằng cách cộng ba cặp khác không.
2. Tìm một tô màu Tait của $K_4$ và của khối lập phương $Q_3$.
3. Trong nửa sau của chứng minh, vì sao mỗi đỉnh của $G_1$ có bậc 2?
:::
