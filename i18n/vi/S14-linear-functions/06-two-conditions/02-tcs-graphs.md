---
title: Giải bằng đồ thị
source: content/S14-linear-functions/06-two-conditions/02-tcs-graphs.md
source_hash: "3afef320"
translator: agent
reviewed_by: ""
---

Hai người bạn đi bộ về phía nhau trên một con đường thẳng. Mỗi người có một quy tắc cho vị trí ở mỗi phút, và đồ thị của mỗi quy tắc là một đường thẳng. Họ gặp nhau tại vị trí và phút phù hợp với cả hai quy tắc. Trên hình, đó là điểm mà hai đường thẳng cắt nhau. Trong mục này, ta chứng minh rằng các nghiệm của một hệ là các điểm chung của hai đồ thị, và giải các hệ bằng cách vẽ.

## Nghiệm là các điểm chung

Đồ thị của một phương trình với $x$ và $y$ là tập hợp các điểm $(x, y)$ có tọa độ làm cho phương trình đúng. Theo Chương 3, đồ thị của một phương trình bậc nhất hai ẩn là một đường thẳng.

::: proposition prop:tcs-meet (Nghiệm và các điểm chung)
Một cặp $(x, y)$ là nghiệm của một hệ hai phương trình với $x$ và $y$ khi và chỉ khi điểm $(x, y)$ nằm trên đồ thị của mỗi phương trình. Với hai phương trình bậc nhất, các nghiệm của hệ là các điểm mà hai đường thẳng gặp nhau.
:::

::: proof
Cặp $(x, y)$ là nghiệm của hệ khi và chỉ khi nó làm cho phương trình thứ nhất đúng và làm cho phương trình thứ hai đúng. Phương trình thứ nhất đúng khi và chỉ khi điểm $(x, y)$ nằm trên đồ thị thứ nhất, và phương trình thứ hai đúng khi và chỉ khi điểm đó nằm trên đồ thị thứ hai. Vậy cặp số là nghiệm khi và chỉ khi điểm nằm trên cả hai đồ thị. Với các phương trình bậc nhất, cả hai đồ thị đều là đường thẳng, theo Chương 3, và các điểm nằm trên cả hai đường thẳng là các điểm mà chúng gặp nhau.
:::

## Phương pháp

Để giải một hệ bằng đồ thị, hãy làm theo bốn bước.

1. Viết mỗi phương trình dưới dạng $y = mx + b$, hoặc $x = k$ với một đường thẳng đứng.
2. Vẽ cả hai đường thẳng trên giấy kẻ ô vuông, với hai điểm của mỗi đường thẳng.
3. Đọc tọa độ của điểm mà hai đường thẳng gặp nhau.
4. Kiểm tra cặp số trong cả hai phương trình của hệ.

Bước 4 là một phần của phương pháp, không phải là phần thêm. Một hình vẽ không bao giờ chính xác, nên chỉ phép kiểm tra mới chứng minh được rằng điểm đó là một nghiệm.

::: example ex:tcs-graph (Một hệ được giải bằng đồ thị)
Giải hệ $x + y = 6$, $x - y = 2$.

Bước 1. Phương trình thứ nhất cho $y = -x + 6$, và phương trình thứ hai cho $y = x - 2$.

Bước 2. Đường thẳng thứ nhất đi qua $(0, 6)$ và $(6, 0)$. Đường thẳng thứ hai đi qua $(0, -2)$ và $(2, 0)$. @fig:tcs-graph cho thấy cả hai đường thẳng.

Bước 3. Hai đường thẳng gặp nhau tại điểm $(4, 2)$.

Bước 4. Kiểm tra: $4 + 2 = 6$ và $4 - 2 = 2$. Cả hai đều đúng, nên $(4, 2)$ là một nghiệm.

Các hệ số góc $-1$ và 1 khác nhau, nên theo Chương 5, hai đường thẳng không song song, và chúng chỉ gặp nhau tại một điểm. Vậy $(4, 2)$ là nghiệm duy nhất.
:::

::: figure fig:tcs-graph {fig=s14-tcs-graph width=0.55}
Các đường thẳng $y = -x + 6$ và $y = x - 2$ gặp nhau tại $(4, 2)$. Cặp $(4, 2)$ là nghiệm của hệ $x + y = 6$, $x - y = 2$.
:::

Một đường thẳng đứng cũng được xử lý theo cùng cách. Đường thẳng $x = 3$ và đường thẳng $y = 2x - 1$ gặp nhau tại nơi $x = 3$ và $y = 2 \times 3 - 1 = 5$. Vậy hệ $x = 3$, $y = 2x - 1$ có nghiệm $(3, 5)$.

## Khi đồ thị chỉ cho một ước lượng

Đồ thị cho thấy rõ điểm gặp nhau khi các tọa độ của nó là số nguyên. Khi chúng là phân số, điểm đó rơi vào giữa các đường của lưới, và ta chỉ có thể ước lượng nó.

::: example ex:tcs-estimate (Một phản ví dụ: đọc không phải là giải)
Giải hệ $y = 2x - 1$, $y = -x + 3$. @fig:tcs-estimate cho thấy hai đường thẳng. Chúng có vẻ gặp nhau gần $(1, 2)$. Nhưng hãy kiểm tra cặp số: $2 \times 1 - 1 = 1$, không phải 2. Phương trình thứ hai đúng, vì $-1 + 3 = 2$, nhưng phương trình thứ nhất sai. Vậy $(1, 2)$ không phải là nghiệm.

Điểm chính xác đến từ phép chứng minh của Chương 5. Trên cả hai đường thẳng, $y$ như nhau, nên $2x - 1 = -x + 3$. Khi đó $3x = 4$, và $x = \tfrac{4}{3}$. Thay giá trị này vào phương trình thứ nhất: $y = \tfrac{8}{3} - 1 = \tfrac{5}{3}$. Kiểm tra phương trình thứ hai: $-\tfrac{4}{3} + 3 = \tfrac{5}{3}$. Nghiệm là $(\tfrac{4}{3}, \tfrac{5}{3})$, một điểm nằm giữa các đường của lưới.
:::

::: figure fig:tcs-estimate {fig=s14-tcs-estimate width=0.55}
Các đường thẳng $y = 2x - 1$ và $y = -x + 3$ gặp nhau tại $(\tfrac{4}{3}, \tfrac{5}{3})$, giữa các đường của lưới. Điểm gần nhất của lưới, $(1, 2)$, không nằm trên đường thẳng thứ nhất.
:::

Vậy một đồ thị cho thấy có bao nhiêu nghiệm, và cho một ước lượng tốt của mỗi nghiệm. Để có các giá trị chính xác, ta cần đại số của Chương 7 và Chương 8. Khi đó đồ thị vẫn là một phép kiểm tra có ích: một câu trả lời chính xác nằm xa điểm gặp nhau trên hình vẽ là có lỗi.

::: pitfall pit:tcs-read-off (Một điểm đọc trên đồ thị)
Bao vẽ $y = 3x - 5$ và $y = -x + 2$, và đọc được điểm gặp nhau $(2, 1)$. Bạn ấy viết nó làm câu trả lời mà không kiểm tra. Phương trình thứ nhất đúng, vì $6 - 5 = 1$, nhưng phương trình thứ hai cho $-2 + 2 = 0$, không phải 1. Điểm chính xác là $(\tfrac{7}{4}, \tfrac{1}{4})$. Hãy thay mọi cặp số đọc trên đồ thị vào cả hai phương trình. Nếu một phép kiểm tra không đúng, cặp số đó chỉ là một ước lượng.
:::

::: check chk:tcs-graph
1. Giải hệ $y = x + 1$, $y = -x + 5$ bằng đồ thị, và kiểm tra câu trả lời của bạn.
2. Giải hệ $2x + y = 4$, $x - y = -1$ bằng đồ thị, và kiểm tra câu trả lời của bạn.
3. Lan đọc được điểm $(1, 3)$ trên đồ thị của bạn ấy cho $y = 4x - 1$ và $y = x + 2$. Nó có phải là nghiệm của hệ không? Tìm nghiệm chính xác.
4. Các đường thẳng $x = -2$ và $y = 3x + 4$ gặp nhau ở đâu?
:::
