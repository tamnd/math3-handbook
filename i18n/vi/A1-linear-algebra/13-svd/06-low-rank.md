---
title: Xấp xỉ tốt nhất với hạng thấp hơn
source: content/A1-linear-algebra/13-svd/06-low-rank.md
source_hash: "820c04b4"
translator: agent
reviewed_by: ""
---

Các tổng riêng $A_k$ của @sec:reading-the-svd giữ lại $k$ mảnh lớn nhất của $A$. Định lý của mục này nói rằng không có ma trận hạng $k$ nào khác gần $A$ hơn. Đây là lý do SVD được dùng để nén dữ liệu: nó tìm ra bản tóm tắt tốt nhất với một kích thước cho trước.

::: theorem thm:eckart-young (Eckart và Young)
Cho $A$ có SVD rút gọn @eq:svd-reduced, và với $k < r$, đặt $A_k = \sigma_1\mathbf{u}_1\mathbf{v}_1^{\mathsf T} + \dots + \sigma_k\mathbf{u}_k\mathbf{v}_k^{\mathsf T}$. Với mọi ma trận $B$ cùng cỡ có $\operatorname{rank} B \le k$,
$$ \lVert A - B \rVert \ge \lVert A - A_k \rVert = \sigma_{k+1} \qquad\text{và}\qquad \lVert A - B \rVert_F \ge \lVert A - A_k \rVert_F = \sqrt{\sigma_{k+1}^2 + \dots + \sigma_r^2} . $$ {#eq:eckart-young}
:::

::: lean thm:eckart-young
:::

Trước hết là hai đẳng thức. Hiệu $A - A_k = \sigma_{k+1}\mathbf{u}_{k+1}\mathbf{v}_{k+1}^{\mathsf T} + \dots + \sigma_r\mathbf{u}_r\mathbf{v}_r^{\mathsf T}$ tự nó đã có dạng một SVD rút gọn, với các giá trị kỳ dị $\sigma_{k+1}, \dots, \sigma_r$. Vậy @thm:norm-sigma cho cả hai chuẩn. Phần khó nằm ở hai bất đẳng thức.

::: proof
*Chuẩn phổ.* Cho $B$ có hạng không quá $k$. Theo @thm:rank-nullity, không gian null của nó có số chiều ít nhất là $n - k$. Bao tuyến tính $S$ của $\mathbf{v}_1, \dots, \mathbf{v}_{k+1}$ có số chiều $k + 1$. Tổng hai số chiều lớn hơn $n$, nên $N(B)$ và $S$ có chung một vectơ đơn vị $\mathbf{x}$. Viết $\mathbf{x} = c_1\mathbf{v}_1 + \dots + c_{k+1}\mathbf{v}_{k+1}$ với $c_1^2 + \dots + c_{k+1}^2 = 1$. Khi đó $B\mathbf{x} = \mathbf{0}$, và các vectơ $\sigma_i c_i \mathbf{u}_i$ trực giao với nhau, nên
$$ \lVert (A - B)\mathbf{x} \rVert^2 = \lVert A\mathbf{x} \rVert^2 = \sigma_1^2c_1^2 + \dots + \sigma_{k+1}^2c_{k+1}^2 \ge \sigma_{k+1}^2(c_1^2 + \dots + c_{k+1}^2) = \sigma_{k+1}^2 . $$
Vậy $\lVert A - B \rVert \ge \sigma_{k+1}$. Lập luận này đúng với mọi $k$ nếu ta đặt $\sigma_i = 0$ với $i > r$.

*Chuẩn Frobenius.* Ta dùng bổ đề dưới đây với $X = A - B$, $Y = B$ và $j = k + 1$. Vì $\operatorname{rank} B \le k$ nên $\sigma_{k+1}(B) = 0$, và bổ đề cho $\sigma_{i+k}(A) \le \sigma_i(A - B)$ với mỗi $i$. Cộng các bình phương,
$$ \lVert A - B \rVert_F^2 = \sum_{i \ge 1} \sigma_i(A - B)^2 \ge \sum_{i \ge 1} \sigma_{i+k}(A)^2 = \sigma_{k+1}^2 + \dots + \sigma_r^2 . $$
:::

Bổ đề này là của Weyl. Ở đây $\sigma_i(X)$ là giá trị kỳ dị thứ $i$ của $X$, và $\sigma_i(X) = 0$ khi $i$ lớn hơn số giá trị kỳ dị.

::: lemma lem:weyl-singular (Bất đẳng thức Weyl)
Với các ma trận $X$ và $Y$ cùng cỡ và mọi $i, j \ge 1$,
$$ \sigma_{i+j-1}(X + Y) \le \sigma_i(X) + \sigma_j(Y) . $$
:::

::: proof
Gọi $X_{i-1}$ và $Y_{j-1}$ là các tổng riêng của SVD của $X$ và $Y$, lần lượt với $i - 1$ và $j - 1$ số hạng. Tổng của chúng có hạng không quá $i + j - 2$. Theo phần chuẩn phổ của @thm:eckart-young, áp dụng cho $X + Y$ với $k = i + j - 2$, và theo bất đẳng thức tam giác,
$$ \sigma_{i+j-1}(X + Y) \le \lVert (X + Y) - (X_{i-1} + Y_{j-1}) \rVert \le \lVert X - X_{i-1} \rVert + \lVert Y - Y_{j-1} \rVert = \sigma_i(X) + \sigma_j(Y) . $$
:::

::: lean lem:weyl-singular
:::

Với ví dụ xuyên suốt và $k = 1$, ma trận sai số là mảnh thứ hai $\begin{bmatrix} 1.5 & -1.5 \\ -0.5 & 0.5 \end{bmatrix}$ của @sec:reading-the-svd. Nó có hạng một, nên cả hai chuẩn của nó đều bằng $\sigma_2 = \sqrt5$. Không có ma trận hạng một nào gần $A$ hơn $\sqrt5$ theo chuẩn nào trong hai chuẩn.

Các sai số tương đối $\sigma_{k+1}/\sigma_1$ và $\lVert A - A_k \rVert_F/\lVert A \rVert_F$ cho biết phép xấp xỉ bỏ sót bao nhiêu phần của $A$. @fig:eckart-young-error vẽ chúng cho bức ảnh cỡ $128 \times 128$ của mục sau. Sai số giảm nhanh lúc đầu và chậm về sau. Cả hai đường cong về không tại $k = 66$, hạng của bức ảnh.

::: figure fig:eckart-young-error {fig=a1-eckart-young-error width=0.7}
Sai số tương đối của xấp xỉ hạng $k$ tốt nhất của bức ảnh cỡ $128 \times 128$ ở @sec:image-compression, theo chuẩn phổ ($\sigma_{k+1}/\sigma_1$) và chuẩn Frobenius, theo $k$. Các điểm đánh dấu ở $k = 1, 5, 20, 50$, các hạng của @fig:compression-ranks.
:::

::: pitfall pit:low-rank-entries
Xấp xỉ hạng $k$ tốt nhất là tốt nhất theo hai chuẩn. Nó không nhất thiết tôn trọng miền giá trị của dữ liệu. Bức ảnh ở mục sau có các mức xám từ 35 đến 250, nhưng xấp xỉ $A_{20}$ của nó có các phần tử lên tới 282.5, vượt quá giá trị lớn nhất 255 mà một tệp ảnh có thể lưu. Một chương trình ghi $A_k$ thành ảnh phải cắt các phần tử về khoảng từ 0 đến 255.
:::

Định lý được Schmidt chứng minh cho chuẩn Frobenius năm 1907, trong một bài báo về phương trình tích phân [@schmidt1907], và được Eckart và Young tìm lại năm 1936 [@eckart1936] khi phân tích các bài trắc nghiệm tâm lý. Năm 1960, Mirsky mở rộng nó cho mọi chuẩn không đổi dưới tác động của các ma trận trực giao; Stewart kể lại câu chuyện này [@stewart1993].

::: check chk:svd-low-rank
1. Một ma trận có các giá trị kỳ dị 10, 3, 1, 0.5. Sai số của xấp xỉ hạng 2 tốt nhất theo cả hai chuẩn là bao nhiêu?
2. Vì sao không có ma trận hạng 1 nào gần $\operatorname{diag}(5, 5)$ hơn $5$ theo chuẩn phổ? Ma trận tốt nhất có duy nhất không?
3. Xấp xỉ hạng $k$ của một ma trận cỡ $m \times n$ lưu bao nhiêu số, nếu bạn giữ $\mathbf{u}_i$, $\sigma_i$ và $\mathbf{v}_i$?
:::
