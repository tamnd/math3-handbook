---
title: Xác suất có điều kiện và công thức Bayes
source: content/D1-discrete-mathematics/15-probability/02-conditional-finite.md
source_hash: "0660c951"
translator: agent
reviewed_by: ""
---

Một mẩu thông tin làm thay đổi các xác suất. Nếu bạn biết rằng tổng của hai con xúc xắc ít nhất là 10, thì việc xúc xắc đỏ ra 6 trở nên dễ xảy ra hơn. Xác suất có điều kiện làm điều này chính xác: ta chỉ giữ lại các kết cục phù hợp với thông tin, và co giãn các trọng số của chúng để tổng lại bằng 1.

## Lấy điều kiện theo một biến cố

::: definition def:conditional-probability-finite (Xác suất có điều kiện)
Cho $B$ là một biến cố với $\mathbb{P}(B) > 0$. **Xác suất có điều kiện** của một biến cố $A$ khi biết $B$ là
$$ \mathbb{P}(A \mid B) = \frac{\mathbb{P}(A \cap B)}{\mathbb{P}(B)} . $$
:::

::: lean def:conditional-probability-finite
:::

Trong không gian đều, đây là một tỉ số các số đếm, $\mathbb{P}(A \mid B) = \lvert A \cap B \rvert / \lvert B \rvert$: các kết cục của $B$ tạo thành một không gian đều mới, và ta đếm các kết cục của $A$ trong đó. Với hai con xúc xắc, biến cố $B$ “tổng ít nhất là 10” có 6 kết cục $(4, 6), (5, 5), (6, 4), (5, 6), (6, 5), (6, 6)$. Ba trong số đó có xúc xắc đỏ ra 6, nên xác suất có điều kiện để xúc xắc đỏ ra 6 là $3/6 = 1/2$, so với $1/6$ khi không có thông tin.

Hàm $A \mapsto \mathbb{P}(A \mid B)$ lại là một xác suất trên $\Omega$: nó cho mỗi kết cục $\omega \in B$ trọng số $p(\omega) / \mathbb{P}(B)$ và cho mỗi kết cục khác trọng số 0. Vậy các quy tắc của @prop:dp-rules đúng cho nó.

Nhân định nghĩa với $\mathbb{P}(B)$, bạn được quy tắc nhân $\mathbb{P}(A \cap B) = \mathbb{P}(B) \, \mathbb{P}(A \mid B)$. Nó tính xác suất của hai biến cố nối tiếp nhau: biến cố thứ nhất, rồi biến cố thứ hai khi biết biến cố thứ nhất. Một cây xác suất, như trong @fig:conditional-tree, vẽ ra quy tắc này.

::: figure fig:conditional-tree {fig=d1-conditional-tree width=0.85}
Một cây xác suất cho hai lần rút không hoàn lại từ một bình có 3 bi đỏ và 2 bi xanh. Mỗi cạnh mang một xác suất có điều kiện khi biết đường đi phía trên nó. Xác suất của một lá là tích dọc theo đường đi của nó, và bốn lá có tổng bằng 1. Bi thứ hai là đỏ ở hai lá được đánh dấu, với tổng $6/20 + 6/20 = 3/5$.
:::

## Công thức xác suất toàn phần

Một phân hoạch của $\Omega$ thành các biến cố $B_1, \dots, B_k$ tách mỗi biến cố $A$ thành các mảnh rời nhau $A \cap B_i$. Cùng với quy tắc nhân, điều này cho quy tắc chính thứ hai.

::: theorem thm:total-probability-finite (Công thức xác suất toàn phần)
Cho $B_1, \dots, B_k$ là các biến cố đôi một rời nhau, có hợp bằng $\Omega$ và $\mathbb{P}(B_i) > 0$ với mọi $i$. Khi đó với mọi biến cố $A$,
$$ \mathbb{P}(A) = \sum_{i=1}^{k} \mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i) . $$ {#eq:dp-total}
:::

::: proof
Các tập $A \cap B_1, \dots, A \cap B_k$ đôi một rời nhau, và hợp của chúng là $A \cap \Omega = A$. Theo phần 2 của @prop:dp-rules và quy nạp theo $k$, $\mathbb{P}(A) = \sum_i \mathbb{P}(A \cap B_i)$. Theo quy tắc nhân, mỗi số hạng bằng $\mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i)$.
:::

::: lean thm:total-probability-finite
:::

Trong @fig:conditional-tree, phân hoạch là theo màu của bi thứ nhất. Bi thứ hai là đỏ với xác suất $\mathbb{P}(\text{đỏ}_2) = \frac{2}{4} \cdot \frac{3}{5} + \frac{3}{4} \cdot \frac{2}{5} = \frac{3}{5}$, giống như với bi thứ nhất. Do tính đối xứng, đây không phải là ngẫu nhiên: mọi thứ tự của năm viên bi đều đồng khả năng, và vị trí thứ hai cũng như vị trí thứ nhất.

## Công thức Bayes

Ta thường biết $\mathbb{P}(A \mid B)$ và muốn tìm $\mathbb{P}(B \mid A)$. Một xét nghiệm cho một bệnh được kiểm tra trên những người bệnh, nhưng một bệnh nhân có kết quả dương tính muốn biết liệu mình có bệnh không. Hai xác suất có điều kiện này được liên hệ với nhau bằng công thức Bayes.

::: theorem thm:bayes-finite (Công thức Bayes)
Cho $B_1, \dots, B_k$ như trong @thm:total-probability-finite, và cho $A$ là một biến cố với $\mathbb{P}(A) > 0$. Khi đó với mọi $j$,
$$ \mathbb{P}(B_j \mid A) = \frac{\mathbb{P}(A \mid B_j) \, \mathbb{P}(B_j)}{\sum_{i=1}^{k} \mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i)} . $$
:::

::: proof
Theo định nghĩa và quy tắc nhân, $\mathbb{P}(B_j \mid A) = \mathbb{P}(A \cap B_j) / \mathbb{P}(A) = \mathbb{P}(A \mid B_j) \, \mathbb{P}(B_j) / \mathbb{P}(A)$. Thay $\mathbb{P}(A)$ bằng tổng @eq:dp-total.
:::

::: lean thm:bayes-finite
:::

::: example ex:dp-test (Một xét nghiệm y khoa)
Một bệnh xảy ra ở 1 phần trăm dân số. Một xét nghiệm cho kết quả dương tính với 95 phần trăm người bệnh và với 5 phần trăm người khỏe. Một người có kết quả dương tính. Gọi $I$ là biến cố “có bệnh” và $T$ là biến cố “dương tính”. Khi đó
$$ \mathbb{P}(I \mid T) = \frac{0.95 \cdot 0.01}{0.95 \cdot 0.01 + 0.05 \cdot 0.99} = \frac{0.0095}{0.059} \approx 0.161 . $$
Vậy một kết quả dương tính chỉ có nghĩa là có bệnh với xác suất khoảng 16 phần trăm. @fig:bayes-test cho thấy lý do bằng các số đếm: trong 10000 người, có 100 người bệnh và 95 người trong số đó có kết quả dương tính, nhưng 495 trong 9900 người khỏe cũng có kết quả dương tính.
:::

::: figure fig:bayes-test {fig=d1-bayes-test width=0.8}
Xét nghiệm của @ex:dp-test trên 10000 người, dưới dạng một bảng số đếm. Cột “dương tính” có $95 + 495 = 590$ người, và chỉ 95 người trong số đó có bệnh, nên $\mathbb{P}(I \mid T) = 95/590 \approx 0.161$.
:::

::: pitfall pit:dp-inverse (Hai xác suất có điều kiện)
$\mathbb{P}(T \mid I) = 0.95$ và $\mathbb{P}(I \mid T) \approx 0.16$ là hai số khác nhau. Khi một bệnh hiếm gặp, phần lớn các kết quả dương tính đến từ số đông những người khỏe, ngay cả khi xét nghiệm tốt. Đừng đổi chỗ biến cố và điều kiện.
:::

## Bài toán Monty Hall

Một trò chơi truyền hình có ba cánh cửa. Một chiếc xe hơi nằm sau một trong số đó, và một con dê nằm sau mỗi cửa còn lại. Bạn chọn một cửa. Người dẫn chương trình, người biết xe ở đâu, mở một cửa khác có dê, và cho bạn cơ hội đổi sang cửa thứ ba. Bạn có nên đổi không? @fig:monty-hall vẽ trò chơi dưới dạng một cây.

::: figure fig:monty-hall {fig=d1-monty-hall width=0.9}
Trò chơi Monty Hall khi lúc đầu bạn chọn cửa 1. Cây tách theo vị trí của xe, rồi theo cửa mà người dẫn chương trình mở. Đổi cửa thì thắng ở các lá mà xe nằm sau cửa 2 hoặc cửa 3, với tổng xác suất $2/3$. Giữ nguyên chỉ thắng khi xe nằm sau cửa 1.
:::

Giả sử bạn chọn cửa 1, và mô hình hóa trò chơi như trong @fig:monty-hall. Xe nằm sau mỗi cửa với xác suất $1/3$. Nếu xe nằm sau cửa 1, người dẫn chương trình mở cửa 2 hoặc cửa 3, mỗi cửa với xác suất $1/2$. Nếu xe nằm sau cửa 2 hoặc cửa 3, người dẫn chương trình buộc phải mở cửa có dê còn lại. Đổi cửa thắng đúng khi cửa bạn chọn lúc đầu giấu một con dê, điều này có xác suất $2/3$. Công thức Bayes cho cùng câu trả lời: biết rằng người dẫn chương trình mở cửa 3, xe nằm sau cửa 2 với xác suất
$$ \frac{1 \cdot \frac{1}{3}}{\frac{1}{2} \cdot \frac{1}{3} + 1 \cdot \frac{1}{3} + 0 \cdot \frac{1}{3}} = \frac{2}{3} . $$
Câu trả lời phụ thuộc vào luật chơi của người dẫn chương trình. Nếu người dẫn chương trình mở một cửa ngẫu nhiên và tình cờ cửa đó có dê, thì đổi cửa chỉ thắng với xác suất $1/2$ (@exr:dp-monty-random).

::: check chk:dp-conditional
1. Gieo hai con xúc xắc và tổng bằng 8. Xác suất để cả hai con xúc xắc đều ra 4 là bao nhiêu?
2. Trong @fig:conditional-tree, tìm xác suất để bi thứ nhất là đỏ khi biết bi thứ hai là đỏ.
3. Trong @ex:dp-test, đổi tỉ lệ người bệnh thành 10 phần trăm. Bây giờ $\mathbb{P}(I \mid T)$ bằng bao nhiêu?
:::
