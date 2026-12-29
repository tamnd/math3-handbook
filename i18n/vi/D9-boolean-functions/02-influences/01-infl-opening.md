---
title: "Ai quyết định?"
source: content/D9-boolean-functions/02-influences/01-infl-opening.md
source_hash: "107f3c8b"
translator: agent
reviewed_by: ""
---

Chín người bỏ phiếu chọn một trong hai ứng viên. Mỗi người tung một đồng xu cân đối, và các phiếu độc lập với nhau. Ta so sánh hai quy tắc. Theo quy tắc thứ nhất, đa số của chín phiếu thắng. Theo quy tắc thứ hai, những người bỏ phiếu ngồi thành ba ủy ban, mỗi ủy ban ba người. Mỗi ủy ban lấy đa số của ba phiếu của mình, và đa số của ba ủy ban thắng.

Cả hai quy tắc đều công bằng với hai ứng viên. Nếu tất cả những người bỏ phiếu đều đổi phiếu thì kết quả cũng đổi. Vậy mỗi ứng viên thắng với xác suất $\frac{1}{2}$. Nhưng quyền lực mà một người bỏ phiếu có được theo hai quy tắc không như nhau.

Hãy cố định người bỏ phiếu 1, và cố định phiếu của tám người kia. Người bỏ phiếu 1 quyết định kết quả nếu hai giá trị của phiếu thứ nhất cho hai kết quả khác nhau. Với quy tắc đa số, điều này xảy ra khi tám phiếu kia chia đều bốn và bốn. Có $\binom{8}{4} = 70$ cách như vậy trong $256$ cách bỏ phiếu của tám người kia, nên xác suất là $\frac{70}{256} \approx 0.273$.

Với quy tắc ủy ban, người bỏ phiếu 1 quyết định khi hai điều xảy ra. Hai thành viên kia của ủy ban thứ nhất bỏ phiếu khác nhau, nên người bỏ phiếu 1 quyết định ủy ban này. Điều đó có xác suất $\frac{1}{2}$. Hai ủy ban kia có kết quả khác nhau, nên ủy ban thứ nhất quyết định kết quả chung. Điều đó cũng có xác suất $\frac{1}{2}$, và nó độc lập với biến cố thứ nhất. Vậy người bỏ phiếu 1 quyết định với xác suất $\frac{1}{4} = 0.25$. @fig:infl-committees cho thấy một bộ phiếu cụ thể.

::: figure fig:infl-committees {fig=d9-infl-committees width=0.8}
Chín phiếu trong ba ủy ban. Một chấm tô kín là phiếu “đúng” ($-1$) và một chấm rỗng là phiếu “sai” ($1$). Hai ủy ban đầu và kết quả chung là “đúng”. Bốn người bỏ phiếu có vòng tròn bao quanh quyết định kết quả: nếu một người trong số họ đổi phiếu thì kết quả đổi. Một chương trình đếm các bộ phiếu và thấy rằng mỗi người bỏ phiếu quyết định trong $128$ của $512$ bộ phiếu.
:::

Vậy quy tắc đa số cho mỗi người bỏ phiếu nhiều quyền lực hơn một chút, $0.273$ so với $0.25$. Tổng theo chín người bỏ phiếu là $\frac{630}{256} \approx 2.46$ với quy tắc đa số và $\frac{9}{4} = 2.25$ với quy tắc ủy ban. Chương này gọi các số đó là các độ ảnh hưởng và tổng độ ảnh hưởng. Ba câu hỏi nảy ra ngay. Quy tắc công bằng nào cho những người bỏ phiếu tổng quyền lực lớn nhất? Một quy tắc có thể vừa công bằng vừa chỉ cho mỗi người bỏ phiếu một quyền lực nhỏ không? Nếu quy tắc là công bằng, quyền lực lớn nhất có thể nhỏ đến mức nào?

Chương này trả lời câu hỏi thứ nhất cho các quy tắc tăng: đó là hàm đa số. Với câu hỏi thứ hai, chương chứng minh một cận dưới, tức là bất đẳng thức Poincaré, và dựng hàm bộ lạc. Quy tắc này gần công bằng, và mỗi người bỏ phiếu của nó đều có quyền lực xấp xỉ $\ln n / n$. Chương 7 chỉ ra rằng $\ln n / n$ là bậc đúng.

::: check chk:infl-opening

1. Với đa số của $5$ người bỏ phiếu, người bỏ phiếu 1 quyết định trong bao nhiêu bộ phiếu trong số $16$ bộ phiếu của những người kia?
2. Với quy tắc ủy ban, người bỏ phiếu 1 có quyết định không khi hai thành viên kia của ủy ban thứ nhất bỏ phiếu giống nhau?
3. Vì sao một quy tắc $f$ với $f(-x) = -f(x)$ cho mỗi ứng viên xác suất $\frac{1}{2}$?
:::
