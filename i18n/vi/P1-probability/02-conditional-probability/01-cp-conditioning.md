---
title: Xác suất có điều kiện
source: content/P1-probability/02-conditional-probability/01-cp-conditioning.md
source_hash: "dbc0139b"
translator: agent
reviewed_by: ""
---

Gieo hai con xúc xắc cân đối, một con màu đỏ và một con màu xanh. Không gian mẫu là tập 36 cặp $(r, b)$ với $r, b \in \{1, \dots, 6\}$, và mỗi cặp có xác suất $1/36$. Gọi $A$ là biến cố “con xúc xắc đỏ ra mặt 6”. Khi đó $\mathbb{P}(A) = 6/36 = 1/6$.

Bây giờ một người bạn nhìn vào hai con xúc xắc và cho bạn biết một điều: tổng ít nhất bằng 10. Gọi biến cố này là $B$. Nó có sáu kết cục: $(4, 6)$, $(5, 5)$, $(6, 4)$, $(5, 6)$, $(6, 5)$ và $(6, 6)$. Các kết cục ngoài $B$ không còn khả năng xảy ra, còn sáu kết cục trong $B$ vẫn đồng khả năng. Ba kết cục trong số đó có con xúc xắc đỏ ra mặt 6. Vậy với thông tin mới, khả năng con xúc xắc đỏ ra mặt 6 là $3/6 = 1/2$, gấp ba lần trước đó.

@fig:cp-conditioning-zoom cho thấy điều gì đã xảy ra. Ta bỏ đi các kết cục ngoài $B$, và nâng các xác suất bên trong $B$ lên theo cùng một tỉ lệ để tổng của chúng lại bằng 1. Xác suất của $A$ trong bức tranh mới là tỉ lệ phần của $B$ bị $A$ phủ: $\mathbb{P}(A \cap B)/\mathbb{P}(B) = (3/36)/(6/36) = 1/2$.

::: figure fig:cp-conditioning-zoom {fig=p1-conditioning-zoom width=1}
Lấy điều kiện như một phép phóng to. (a) 36 kết cục của hai con xúc xắc, với biến cố $B$ (tổng ít nhất bằng 10) được tô đậm và biến cố $A$ (xúc xắc đỏ ra mặt 6) được đóng khung. (b) Chỉ còn lại $B$, và mỗi kết cục trong sáu kết cục của nó có xác suất $1/6$. Ba kết cục của $A \cap B$ có xác suất $1/2$.
:::

::: definition def:conditional-probability (Xác suất có điều kiện)
Cho $(\Omega, \mathcal{F}, \mathbb{P})$ là một không gian xác suất và cho $B$ là một biến cố với $\mathbb{P}(B) > 0$. Với mỗi biến cố $A$, **xác suất có điều kiện** của $A$ khi biết $B$ là
$$\mathbb{P}(A \mid B) = \frac{\mathbb{P}(A \cap B)}{\mathbb{P}(B)}.$$
:::

::: lean def:conditional-probability
:::

Ta đọc $\mathbb{P}(A \mid B)$ là “xác suất của $A$ khi biết $B$”. Biến cố $B$ là điều ta biết. Định nghĩa không nói rằng $B$ xảy ra trước $A$ về thời gian; nó chỉ nói rằng ta tính toán bên trong $B$.

::: example ex:cp-cards (Một lá bài từ cỗ bài)
Rút một lá bài từ một cỗ 52 lá đã được xáo kỹ. Gọi $K$ là biến cố “lá bài là lá K” và $F$ là biến cố “lá bài là lá bài hình” (lá J, lá Q hoặc lá K). Có 12 lá bài hình và 4 lá K, và mỗi lá K là một lá bài hình. Vậy $\mathbb{P}(K \cap F) = 4/52$, $\mathbb{P}(F) = 12/52$ và
$$\mathbb{P}(K \mid F) = \frac{4/52}{12/52} = \frac{1}{3}.$$
Theo thứ tự ngược lại, $\mathbb{P}(F \mid K) = (4/52)/(4/52) = 1$: mỗi lá K đều là một lá bài hình.
:::

Định nghĩa đòi hỏi $\mathbb{P}(B) > 0$. Khi $\mathbb{P}(B) = 0$, phân số có dạng $0/0$, và định nghĩa không cho ta điều gì.

::: example ex:cp-zero-condition (Một điều kiện có xác suất bằng không)
Chọn một điểm $U$ đều trong $[0, 1]$, như ở Chương 1. Biến cố $B = \{U = 1/2\}$ có xác suất $0$, nên $\mathbb{P}(U \le 1/4 \mid U = 1/2)$ không được định nghĩa bởi @def:conditional-probability. Dù vậy, câu hỏi vẫn có nghĩa: nếu ta biết $U = 1/2$ thì $U \le 1/4$ là sai. Chương 8 cho những điều kiện như vậy một ý nghĩa thông qua phân phối có điều kiện. Trong chương này, mỗi điều kiện đều có xác suất dương.
:::

Điều quan trọng nhất về xác suất có điều kiện là nó lại là một độ đo xác suất. Vì vậy mọi điều Chương 1 đã chứng minh cho $\mathbb{P}$ cũng đúng cho $\mathbb{P}(\,\cdot \mid B)$.

::: theorem thm:conditional-is-probability (Lấy điều kiện cho một độ đo xác suất)
Cho $B$ là một biến cố với $\mathbb{P}(B) > 0$. Hàm $Q$ trên $\mathcal{F}$ cho bởi $Q(A) = \mathbb{P}(A \mid B)$ là một độ đo xác suất trên $(\Omega, \mathcal{F})$, và $Q(B) = 1$.
:::

::: proof
Ta kiểm tra các tiên đề của Chương 1. Với mỗi biến cố $A$, ta có $\mathbb{P}(A \cap B) \ge 0$, nên $Q(A) \ge 0$. Tiếp theo, $Q(\Omega) = \mathbb{P}(\Omega \cap B)/\mathbb{P}(B) = \mathbb{P}(B)/\mathbb{P}(B) = 1$.

Để chứng minh tính cộng tính đếm được, cho $A_1, A_2, \dots$ là các biến cố đôi một rời nhau. Khi đó các biến cố $A_1 \cap B, A_2 \cap B, \dots$ cũng đôi một rời nhau, và hợp của chúng là $\left(\bigcup_i A_i\right) \cap B$. Theo tính cộng tính đếm được của $\mathbb{P}$,
$$Q\Big(\bigcup_{i=1}^{\infty} A_i\Big) = \frac{\mathbb{P}\big(\bigcup_i (A_i \cap B)\big)}{\mathbb{P}(B)} = \sum_{i=1}^{\infty} \frac{\mathbb{P}(A_i \cap B)}{\mathbb{P}(B)} = \sum_{i=1}^{\infty} Q(A_i).$$
Vậy $Q$ là một độ đo xác suất. Cuối cùng, $Q(B) = \mathbb{P}(B)/\mathbb{P}(B) = 1$.
:::

::: lean thm:conditional-is-probability
:::

Như vậy các quy tắc của Chương 1 vẫn đúng khi biết $B$. Chẳng hạn $\mathbb{P}(A^c \mid B) = 1 - \mathbb{P}(A \mid B)$, và $\mathbb{P}(A_1 \cup A_2 \mid B) \le \mathbb{P}(A_1 \mid B) + \mathbb{P}(A_2 \mid B)$. Ta cũng có thể lấy điều kiện lần thứ hai. Nếu $C$ là một biến cố với $\mathbb{P}(B \cap C) > 0$, thì lấy điều kiện của $Q$ theo $C$ cho
$$Q(A \mid C) = \frac{Q(A \cap C)}{Q(C)} = \frac{\mathbb{P}(A \cap C \cap B)/\mathbb{P}(B)}{\mathbb{P}(C \cap B)/\mathbb{P}(B)} = \mathbb{P}(A \mid B \cap C).$$
Biết $B$ rồi biết $C$ cũng giống như biết $B \cap C$ ngay một lúc.

::: example ex:cp-urn (Hai lần rút từ một hộp)
Một hộp chứa 3 quả bóng đỏ và 2 quả bóng xanh. Ta rút lần lượt hai quả bóng, không trả quả thứ nhất lại. Xác suất để quả thứ hai màu đỏ, khi biết quả thứ nhất màu đỏ, là bao nhiêu?

Đánh số các quả bóng từ 1 đến 5, trong đó các quả 1, 2 và 3 màu đỏ. Một kết cục là một cặp có thứ tự gồm hai quả bóng khác nhau, nên có $5 \cdot 4 = 20$ kết cục, tất cả đồng khả năng. Gọi $R_1$ là biến cố “quả thứ nhất màu đỏ” và $R_2$ là biến cố “quả thứ hai màu đỏ”. Biến cố $R_1$ có $3 \cdot 4 = 12$ kết cục, và $R_1 \cap R_2$ có $3 \cdot 2 = 6$ kết cục. Vậy
$$\mathbb{P}(R_2 \mid R_1) = \frac{6/20}{12/20} = \frac{1}{2}.$$
Kết quả này khớp với cách nhìn trực tiếp: sau khi một quả đỏ đã được lấy ra, hộp còn 2 quả đỏ và 2 quả xanh, và một nửa trong số đó màu đỏ. Trong thực tế, ta thường biết một xác suất có điều kiện như vậy từ mô tả của phép thử, và ta dùng nó để tính các xác suất khác. Mục sau làm đúng điều này.
:::

::: pitfall
$\mathbb{P}(A \mid B)$ và $\mathbb{P}(B \mid A)$ là hai số khác nhau. Trong @ex:cp-cards, $\mathbb{P}(K \mid F) = 1/3$ còn $\mathbb{P}(F \mid K) = 1$. Trong xét nghiệm sàng lọc ở đầu chương, xác suất xét nghiệm dương tính khi biết người đó mắc bệnh là $0.95$, còn xác suất mắc bệnh khi biết xét nghiệm dương tính là khoảng $0.28$. Nhầm lẫn hai số này là lỗi phổ biến nhất với xác suất có điều kiện, và @sec:cp-puzzles cho thấy cái giá của nó trước tòa án.
:::

::: check chk:cp-conditioning
1. Gieo hai con xúc xắc cân đối. Tìm xác suất để hai con ra cùng một số, khi biết tổng bằng 8.
2. Một gia đình có hai con. Viết B cho con trai và G cho con gái, con lớn viết trước. Mỗi thứ tự trong bốn thứ tự $\mathrm{BB}, \mathrm{BG}, \mathrm{GB}, \mathrm{GG}$ có xác suất $1/4$. Tìm xác suất để cả hai con đều là con gái, khi biết con đầu là con gái.
3. Dùng @thm:conditional-is-probability để giải thích vì sao $\mathbb{P}(A \mid B) \le 1$ với mọi biến cố $A$.
:::
