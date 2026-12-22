---
title: "Ước và định lý Riemann-Roch trên đường cong"
source: content/G7-algebraic-varieties/08-divisors-riemann-roch/index.md
source_hash: "9a480b23"
translator: agent
reviewed_by: ""
---

Có bao nhiêu hàm sống trên một đường cong? Trên đường thẳng xạ ảnh, bạn có thể chọn các không điểm và các cực điểm tùy ý. Điều kiện duy nhất là số không điểm bằng số cực điểm, khi mỗi điểm được đếm theo cấp của nó (@fig:cdiv-opening). Trên một đường bậc ba trơn, điều kiện đó vẫn cần nhưng không đủ. Không có hàm nào trên một đường bậc ba như thế có một cực điểm đơn và không có cực điểm nào khác. Vậy một hàm trên một đường cong cho trước có thể có những không điểm và cực điểm nào?

::: figure fig:cdiv-opening {fig=g7-cdiv-opening width=0.95}
Hàm $f = t^2(t - 2)/(t - 1)$ trên đường thẳng xạ ảnh. Hàm này có một không điểm kép tại $0$, một không điểm đơn tại $2$, một cực điểm đơn tại $1$ và một cực điểm kép tại $\infty$. Các cấp $2$, $1$, $-1$ và $-2$ có tổng bằng $0$.
:::

Chương này trả lời câu hỏi cho mọi đường cong xạ ảnh trơn trên một trường đóng đại số, trong mọi đặc số. Ta viết yêu cầu về các không điểm và cực điểm thành một ước $D$, tức là một tổng hữu hạn các điểm với hệ số nguyên. Các hàm có cực điểm không tệ hơn mức $D$ cho phép lập thành một không gian vectơ $L(D)$ có số chiều hữu hạn $l(D)$. Định lý Riemann-Roch tính số chiều này:
$$ l(D) - l(K - D) = \deg D + 1 - g . $$
Số $g$ là giống của đường cong, còn $K$ là một ước gắn với đường cong, xác định sai khác ước của một hàm. Đường thẳng có giống $0$ và một đường bậc ba trơn có giống $1$.

Chứng minh dùng trường hàm của đường cong và đại số tuyến tính. Không có tích phân nào và cũng không có mặt có quai nào xuất hiện. Sau đó ta dùng định lý để nhúng các đường cong vào các không gian xạ ảnh, và để mô tả mọi đường cong giống $0$ và $1$. Ta cũng dùng nó để tìm giống của một đường cong phẳng và của một phủ. Mục cuối so sánh chứng minh này với chứng minh bằng giải tích trên $\mathbb{C}$.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm cấp của một hàm tại một điểm của một đường cong trơn, và tìm ước của hàm đó;
- tìm bậc của một cấu xạ giữa các đường cong và đếm các điểm của các thớ của nó kể cả bội;
- tính số chiều của $L(D)$ trên đường thẳng, trên một đường bậc ba và trên các đường cong $y^2 = h(x)$, bằng tay và bằng một chương trình;
- chứng minh định lý Riemann-Roch bằng các phân bố, và nói mỗi số hạng trong bốn số hạng của nó đếm cái gì;
- dùng định lý để nhúng một đường cong, và để tìm một phương trình cho một đường cong có giống nhỏ;
- tìm giống của một đường cong từ các vi phân, từ bậc của nó trong mặt phẳng hoặc từ một phủ.

## Kiến thức cần có

Từ cuốn sách này bạn cần các chương sau.

- Chương 3: cấu xạ và ánh xạ hữu tỉ, ảnh đóng của một đa tạp xạ ảnh, trường hàm.
- Chương 4: cấu xạ hữu hạn, và số chiều của một tập được cắt ra bởi một phương trình.
- Chương 5: các điểm trơn, và chuỗi lũy thừa của một hàm tại một điểm trơn.
- Chương 7: các định lý Bézout và Max Noether về đường cong phẳng, cùng với các số giao. Các Mục 8.2, 8.3, 8.7 và 8.8 cần đến chúng.

Từ A2 bạn cần [[quotient-space|không gian thương]] và [[dual-space|không gian đối ngẫu]]. Từ A5 bạn cần [[transcendence-degree|bậc siêu việt]], [[separable-extension|mở rộng tách được]] và [[field-trace|vết]] của một mở rộng trường. [[nakayama-lemma|Bổ đề Nakayama]] nằm trong A6. Từ A7 bạn cần [[local-ring|vành địa phương]], [[integral-closure|bao đóng nguyên]] (Chương 5), và [[discrete-valuation-ring|vành định giá rời rạc]] cùng với [[dedekind-domain|miền Dedekind]] (Chương 10). Mục 8.10 so sánh các kết quả với G6. Bạn có thể đọc mọi mục khác mà không cần đến G6.
