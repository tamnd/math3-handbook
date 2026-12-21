---
title: Các chứng minh khác và cái giá về phép chọn
source: content/G1-topology/09-tychonoff/03-tych-choice.md
source_hash: "4aff6768"
translator: agent
reviewed_by: ""
---

Định lý Tychonoff có nhiều chứng minh, và mỗi chứng minh đều dùng tiên đề chọn. Mục này đưa ra một chứng minh thứ hai, bằng tiền cơ sở, rồi chỉ ra tại sao không chứng minh nào tránh được phép chọn.

## Bổ đề tiền cơ sở Alexander

Để kiểm tra tính compact, ta cần mọi phủ mở. Năm 1939, J. W. Alexander đã chứng tỏ rằng chỉ cần các phủ bởi các tập của một tiền cơ sở [@alexander1939].

::: theorem thm:tych-alexander (Bổ đề tiền cơ sở Alexander)
Cho $\mathcal{S}$ là một tiền cơ sở của tôpô của $X$ (@def:tsp-subbasis). Nếu mỗi phủ của $X$ bởi các phần tử của $\mathcal{S}$ có một phủ con hữu hạn thì $X$ compact.
:::

Chứng minh dùng bổ đề Zorn (@thm:cho-zorn). Giả sử $X$ không compact. Trong các phủ mở của $X$ không có phủ con hữu hạn, bổ đề Zorn cho một phủ tối đại $\mathcal{C}$. Các phần tử của $\mathcal{C}$ nằm trong $\mathcal{S}$ không thể phủ $X$, và một điểm mà chúng bỏ sót dẫn tới một phủ con hữu hạn của $\mathcal{C}$. @exr:tych-alexander-proof yêu cầu các chi tiết.

Tôpô tích có tiền cơ sở gồm các tập $p_i^{-1}(U)$ với $U$ mở trong $X_i$. Với tiền cơ sở này, bổ đề cho một chứng minh thứ hai của @thm:tych-tychonoff.

::: proof (Chứng minh thứ hai của @thm:tych-tychonoff)
Cho $\mathcal{C}$ là một phủ của $\prod_i X_i$ bởi các tập tiền cơ sở. Với mỗi $i$, cho $\mathcal{C}_i$ là họ các tập mở $U \subseteq X_i$ với $p_i^{-1}(U) \in \mathcal{C}$. Giả sử không $\mathcal{C}_i$ nào phủ $X_i$. Khi đó với mỗi $i$, chọn một điểm $x_i \in X_i$ không nằm trong phần tử nào của $\mathcal{C}_i$. Điểm $x = (x_i)$ không nằm trong phần tử nào của $\mathcal{C}$, điều này sai. Vậy có một $\mathcal{C}_i$ phủ $X_i$. Vì $X_i$ compact, hữu hạn phần tử $U_1, \dots, U_n$ của $\mathcal{C}_i$ phủ $X_i$, và khi đó $p_i^{-1}(U_1), \dots, p_i^{-1}(U_n)$ phủ tích. Theo @thm:tych-alexander, tích là compact.
:::

::: lean thm:tych-alexander
:::

Ở đây phép chọn lại xuất hiện hai lần: trong bổ đề Zorn, và trong việc chọn các điểm $x_i$.

Một chứng minh thứ ba dùng lưới. Mỗi lưới có một lưới con phổ dụng (@exr:fil-universal-subnet), và một không gian compact đúng khi mỗi lưới phổ dụng trong nó hội tụ. Ảnh của một lưới phổ dụng qua một ánh xạ là phổ dụng, nên phép chiếu của nó tới mỗi nhân tử compact hội tụ. Theo @lem:tych-projection và phần 1 của @thm:fil-nets-filters, lưới phổ dụng hội tụ trong tích. Đây là chứng minh bằng siêu lọc, viết bằng ngôn ngữ của lưới.

## Định lý Tychonoff kéo theo tiên đề chọn

Năm 1950, J. L. Kelley đã chứng tỏ rằng định lý không thể được chứng minh nếu không có tiên đề chọn [@kelley1950]. Ta làm việc trong ZF, các tiên đề của F3 bỏ đi tiên đề chọn.

::: theorem thm:tych-kelley (Định lý Kelley)
Giả sử mỗi tích của các không gian compact là compact. Khi đó mỗi họ $(X_i)_{i \in I}$ các tập khác rỗng có một hàm chọn.
:::

::: proof
Cố định một điểm $\infty$ không nằm trong $X_i$ nào. Đặt $Y_i = X_i \cup \{ \infty \}$, và cho các tập mở của $Y_i$ là $\emptyset$, $\{ \infty \}$ và các tập có phần bù hữu hạn. Các tập này tạo thành một tôpô. Không gian $Y_i$ compact: trong một phủ mở, một phần tử chứa một điểm của $X_i$ có phần bù hữu hạn, và hữu hạn phần tử nữa phủ phần bù đó. Tập $X_i$ đóng, vì phần bù $\{ \infty \}$ của nó mở.

Tích $Y = \prod_i Y_i$ khác rỗng mà không cần phép chọn nào, vì nó chứa điểm có mọi tọa độ bằng $\infty$. Theo giả thiết, $Y$ compact. Các tập $F_i = p_i^{-1}(X_i)$ đóng trong $Y$. Chúng có tính chất giao hữu hạn: với các chỉ số $i_1, \dots, i_n$, chọn $x_k \in X_{i_k}$ với $k = 1, \dots, n$, việc này chỉ cần hữu hạn lần chọn. Điểm có tọa độ $x_k$ tại $i_k$ và $\infty$ ở các chỗ khác nằm trong $F_{i_1} \cap \dots \cap F_{i_n}$. Theo @thm:tcpt-fip, giao của mọi $F_i$ khác rỗng. Một điểm $y$ của giao này có $y_i \in X_i$ với mỗi $i$, nên $i \mapsto y_i$ là một hàm chọn.
:::

@fig:tych-kelley vẽ các không gian của chứng minh. Mỗi tập đóng $F_i$ chứa các điểm có tọa độ $i$ là một lựa chọn thực sự, và giao của chúng chứa các hàm chọn.

::: figure fig:tych-kelley {fig=g1-tych-kelley width=0.85}
Các không gian của Kelley $Y_i = X_i \cup \{ \infty \}$ với bốn chỉ số, mỗi tập $X_i$ trên một hàng riêng. Đường nét đứt lấy các điểm của $X_1$ và $X_2$ và điểm $\infty$ ở các hàng khác: nó nằm trong $F_1 \cap F_2$. Đường liền lấy một điểm của mỗi $X_i$: nó nằm trong mọi tập $F_i$, và nó là một hàm chọn.
:::

Các không gian $Y_i$ không Hausdorff, vì khi $X_i$ vô hạn, mỗi tập mở chứa một điểm của $X_i$ giao với mọi tập mở khác như vậy. Điều này không phải ngẫu nhiên. Trường hợp của định lý Tychonoff cho các không gian Hausdorff compact tương đương, trong ZF, với bổ đề siêu lọc, và bổ đề siêu lọc không kéo theo tiên đề chọn. Ta phát biểu hai sự kiện này mà không chứng minh. Bảng cho cái giá của mỗi phát biểu trong chương này.

| Phát biểu | Nguyên lý cần đến, trong ZF |
| --- | --- |
| Tích hữu hạn của các không gian compact là compact | không cần gì |
| Tích của các không gian Hausdorff compact là compact | bổ đề siêu lọc, và phát biểu tương đương với nó |
| Tích của các không gian compact là compact | tiên đề chọn, và phát biểu tương đương với nó |
| Tích của các không gian rời rạc hữu hạn, như $\{ 0, 1 \}^J$, là compact | bổ đề siêu lọc |

::: check chk:tych-choice
1. Trong chứng minh thứ hai, các điểm $x_i$ được chọn ở đâu, và tại sao cần một phép chọn?
2. Trong chứng minh của Kelley, tại sao việc chọn các điểm $x_k$ không cần tiên đề chọn?
3. Chứng tỏ rằng các tập đóng của không gian $Y_i$ của Kelley là $\emptyset$, $Y_i$, $X_i$ và các tập hữu hạn, nên mỗi điểm của $Y_i$ là đóng.
:::
