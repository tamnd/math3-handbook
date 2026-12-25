---
title: "Định lý Cohen"
source: content/F9-forcing/06-independence-of-ch/04-cnch-theorem.md
source_hash: "fc386955"
translator: agent
reviewed_by: ""
---

Bây giờ ta có đủ mọi phần. Poset $\operatorname{Fn}(\omega_2^M \times \omega, 2)$ cho $\aleph_2$ số thực khác nhau, nếu $\omega_2^M$ là bản số không đếm được thứ hai của mở rộng. Giả thiết này đúng, vì poset có ccc trong $M$.

## CH sai trong mở rộng

::: theorem thm:cnch-not-ch (Cohen: CH sai trong một mở rộng)
Cho $M$ là một mô hình bắc cầu đếm được của ZFC. Cho $\kappa$ là một bản số vô hạn của $M$, đặt $\mathbb{P} = \operatorname{Fn}(\kappa \times \omega, 2)$, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$. Khi đó:

1. Tập $M[G]$ là một mô hình bắc cầu đếm được của ZFC, có cùng các bản số và các độ đồng cuối như $M$;
2. Phát biểu $2^{\aleph_0} \ge \kappa$ đúng trong $M[G]$.

Nói riêng, với $\kappa = \omega_2^M$, phát biểu $2^{\aleph_0} \ge \aleph_2$ đúng trong $M[G]$, và CH sai trong $M[G]$.
:::

::: proof
*Phần 1.* Tập $M[G]$ là một mô hình bắc cầu đếm được của ZFC theo @thm:fnam-zfc. Tập $\{0, 1\}$ đếm được, nên $\mathbb{P}$ có ccc trong $M$ theo @prop:cnch-ccc. Bây giờ dùng @thm:cnch-ccc-cardinals.

*Phần 2.* Theo @lem:cnch-rows, trong $M[G]$ có một đơn ánh từ $\kappa$ vào $2^\omega$. Theo phần 1, $\kappa$ là một bản số trong $M[G]$. Vậy $2^{\aleph_0} \ge \kappa$ trong $M[G]$.

Cho $\kappa = \omega_2^M$. Khi đó $\kappa = \omega_2^{M[G]}$ theo phần 1. Vậy $2^{\aleph_0} \ge \aleph_2 > \aleph_1$ đúng trong $M[G]$.
:::

Hãy xem ai làm việc gì. Người trong $M$ dựng poset và chứng minh ccc. Bộ lọc $G$ đến từ bên ngoài, và nó tồn tại vì $M$ đếm được. Kết luận nói về $M[G]$. Không bước nào quyết định xem CH có đúng trong $M$ hay không, và không bước nào nói gì về CH trong $\mathbf{V}$.

Ta chưa biết continuum của $M[G]$ *lớn đến đâu*. Nó ít nhất là $\aleph_2$. Mục 6.5 tìm ra giá trị chính xác.

## Tính độc lập của CH

Một mô hình $M[G]$ là một tập trong tay ta. Định lý Cohen nói về các chứng minh, và Mục 5.8 dẫn từ các mô hình đến các chứng minh.

::: theorem thm:cnch-independence (Gödel và Cohen: CH là độc lập)
1. Nếu ZFC phi mâu thuẫn, thì ZFC cùng với $\neg$CH phi mâu thuẫn.
2. Nếu ZF phi mâu thuẫn, thì ZFC không chứng minh được CH và cũng không chứng minh được $\neg$CH.
:::

::: proof
*Phần 1.* Ta dùng @thm:fnam-consistency với câu $\psi = \neg$CH. Chứng minh của @thm:cnch-not-ch là một văn bản hữu hạn. Nó dùng hữu hạn tiên đề của ZFC trong $M$. Một số tiên đề phục vụ định lý forcing cho hữu hạn công thức xuất hiện trong chứng minh. Các tiên đề còn lại phục vụ các bản số $\omega_1^M$ và $\omega_2^M$, bổ đề hệ Δ, chặn trên cho hợp, và xấp xỉ trong $M$. Chứng minh cũng dùng hữu hạn tiên đề trong $M[G]$, và theo phần 2 của @thm:fnam-zfc, có một danh sách hữu hạn các tiên đề trong $M$ cho các tiên đề này. Cho $\Lambda_0$ là danh sách hữu hạn gồm tất cả các tiên đề đó. Khi đó ZFC chứng minh được rằng với mỗi mô hình bắc cầu đếm được $M$ của $\Lambda_0$, có $\mathbb{P} \in M$ và $G$ sao cho $\neg$CH đúng trong $M[G]$. Đây là giả thiết của @thm:fnam-consistency.

*Phần 2.* Giả sử ZF phi mâu thuẫn. Theo @thm:gchl-consistency, ZFC cùng với GCH phi mâu thuẫn. CH là một phần của GCH, nên ZFC không chứng minh được $\neg$CH. ZFC cũng phi mâu thuẫn, và theo phần 1, ZFC cùng với $\neg$CH phi mâu thuẫn. Vậy ZFC không chứng minh được CH.
:::

Đây là cột mốc của tập sách này: **tính độc lập của giả thuyết continuum**. Không thể bỏ giả thiết “ZF phi mâu thuẫn” đi. Nếu ZF mâu thuẫn, thì ZF chứng minh được mọi câu, kể cả CH và $\neg$CH.

@fig:cnch-milestone cho thấy ba mô hình của câu chuyện. Trong $\mathbf{L}$, continuum là $\aleph_1$, vì mỗi số thực của $\mathbf{L}$ xuất hiện ở một tầng đếm được. Từ $M$ ta đi lên $M[G]$ và thêm các số thực mà $M$ không có.

::: figure fig:cnch-milestone {fig=f9-cnch-milestone width=0.95}
Ba mô hình bắc cầu có cùng các số thứ tự: $\mathbf{L}$ đọc trong $M$, mô hình $M$, và mở rộng $M[G]$ của $M$ bởi $\operatorname{Fn}(\omega_2^M \times \omega, 2)$. CH đúng trong mô hình nhỏ nhất và sai trong mô hình lớn nhất. Trong $M$, CH có thể đúng hoặc sai. Hai mũi tên là cách dựng của Chương 3 và cách dựng của chương này.
:::

## Chứng minh cần những gì

Đây là toàn bộ chuỗi suy luận, từ đầu tập sách đến định lý. Hãy đọc danh sách từ cuối lên nếu bạn muốn thấy vì sao một chương nào đó có mặt.

1. Một danh sách hữu hạn các tiên đề có một mô hình bắc cầu đếm được (Mục 1.7). Vậy ta không cần mô hình nào của toàn bộ ZFC.
2. Lớp $\mathbf{L}$ là một mô hình của ZFC và GCH (Chương 2 và Chương 3). Kết quả này cho một nửa của định lý.
3. Một mô hình đếm được có các bộ lọc generic (Mục 4.3).
4. Mở rộng $M[G]$ là một mô hình của ZFC, và mọi điều đúng trong $M[G]$ đều được một điều kiện cưỡng bức (Chương 5).
5. Các phản xích của $\operatorname{Fn}(\omega_2 \times \omega, 2)$ là đếm được, theo bổ đề hệ Δ (Mục 6.2).
6. Vậy các bản số vẫn là các bản số (Mục 6.3), và $\aleph_2$ số thực khác nhau vẫn là $\aleph_2$ số thực khác nhau.

Các điểm 1, 3 và 4 trong danh sách là phương pháp chung. Các điểm 5 và 6 dành riêng cho poset này. Với một phát biểu khác, ta cần một poset khác và những lập luận mới ở hai điểm này.

## Những điều mà tính độc lập không nói

Định lý dễ bị hiểu sai, nên ta liệt kê những điều mà nó *không* nói.

- Định lý không nói rằng CH “không đúng cũng không sai”. Nó nói rằng một số chứng minh không tồn tại. Trong mỗi mô hình của ZFC, phát biểu này đúng hoặc sai.
- Định lý không nói rằng các tiên đề *mới* không thể quyết định CH. Nếu bạn thêm $\mathbf{V} = \mathbf{L}$ vào ZFC, thì CH là một định lý. Các tiên đề khác bác bỏ CH, và Mục 9.8 nêu tên hai tiên đề như vậy.
- Định lý không nói rằng ZFC phi mâu thuẫn. Đây là một giả thiết.
- Định lý không nói rằng mọi bài toán mở của toán học đều có thể độc lập theo cách này. Một phát biểu mà trong đó mọi lượng từ đều chạy trên các số tự nhiên có cùng giá trị chân lý trong $M$ và trong $M[G]$. Vậy không có lập luận forcing nào thuộc loại của ta có thể chỉ ra rằng giả thuyết Goldbach là độc lập.

::: pitfall
“CH là độc lập” là một phát biểu gồm hai nửa, và hai nửa này có hai chứng minh khác nhau. Mô hình $M[G]$ không cho gì cho nửa “ZFC không chứng minh được $\neg$CH”. Ngược lại, phương pháp của Chương 2 không thể cho nửa kia. Trong Chương 2, ta đã định nghĩa một lớp, và lớp này là một mô hình. Nếu $\mathbf{V} = \mathbf{L}$, thì lớp bắc cầu duy nhất chứa mọi số thứ tự và là một mô hình của ZFC là $\mathbf{L}$, và CH đúng trong $\mathbf{L}$.
:::

::: check chk:cnch-theorem
1. Trong @thm:cnch-not-ch, cho $M$ là một mô hình mà trong đó $2^{\aleph_0} = \aleph_7$. Định lý nói gì về $M[G]$ với $\kappa = \omega_2^M$?
2. Phần 1 của @thm:cnch-independence cần những mục nào của tập sách này, và không cần những mục nào?
3. Một sinh viên nói: “$M[G]$ chỉ có đếm được số thực, nên $2^{\aleph_0} \ge \aleph_2$ không thể đúng trong đó.” Hãy trả lời bằng hai câu.
4. Câu “ZFC chứng minh được CH hoặc ZFC chứng minh được $\neg$CH” có giống câu “ZFC chứng minh được (CH hoặc $\neg$CH)” không? Câu nào trong hai câu này đúng?
:::
