---
title: "Công thức De Moivre"
source: content/S23-vectors-and-complex-numbers/09-de-moivre/index.md
source_hash: "8a1387f0"
translator: agent
reviewed_by: ""
---

$(1 + i)^{20}$ bằng bao nhiêu? Nhân tay hai mươi lần thì mất nhiều thời gian, và chỉ một lần sơ suất là kết quả sai. Chương 8 cho ta một cách ngắn hơn. Mỗi thừa số $1 + i$ quay mặt phẳng một góc $\pi/4$ và kéo giãn nó $\sqrt{2}$ lần. Vì thế các lũy thừa của $1 + i$ nằm trên một đường xoắn ốc (@fig:moivre-opening), và lũy thừa bậc hai mươi có môđun $(\sqrt{2})^{20} = 1024$ và acgumen $20 \cdot \pi/4 = 5\pi$. Góc $5\pi$ chỉ cùng hướng với góc $\pi$, nên $(1 + i)^{20} = -1024$.

::: figure fig:moivre-opening {fig=s23-moivre-opening width=0.75}
Các lũy thừa $(1 + i)^n$ với $n = 0, 1, \dots, 8$. Mỗi bước quay thêm $\pi/4$ và kéo giãn $\sqrt{2}$ lần, nên các điểm nằm trên một đường xoắn ốc. Sau tám bước, góc quay là $2\pi$, và $(1 + i)^8 = 16$.
:::

Quy tắc tính lũy thừa này là công thức De Moivre. Trong chương này ta chứng minh nó, rồi dùng nó để tìm công thức cho $\cos n\theta$ và $\sin n\theta$, và để tính tổng của nhiều côsin cùng lúc. Cuối chương ta viết $\cos\theta + i\sin\theta$ thành $e^{i\theta}$, và các quy tắc của chương trở thành các quy tắc của lũy thừa.

## Mục tiêu

Học xong chương này, bạn có thể:

1. tính lũy thừa của một số phức bằng công thức De Moivre, kể cả với số mũ âm;
2. tìm công thức cho $\cos n\theta$ và $\sin n\theta$, và viết các lũy thừa của $\cos\theta$ qua côsin của các bội của $\theta$;
3. tính các tổng như $\cos\theta + \cos 2\theta + \dots + \cos n\theta$ dưới dạng thu gọn;
4. viết một số phức ở dạng mũ $re^{i\theta}$ và tính toán với dạng này;
5. giải thích vì sao công thức chỉ đúng với số mũ nguyên, và vì sao từ $e^{i\alpha} = e^{i\beta}$ không suy ra được $\alpha = \beta$.

## Kiến thức cần có

Bạn cần Chương 8: dạng lượng giác, quy tắc nhân @thm:polar-product và quy tắc chia @prop:polar-quotient. Từ các tập trước, bạn cần phép chứng minh quy nạp, khai triển của $(a + b)^n$ với $n$ nhỏ, và tổng của một cấp số nhân. Ở Mục 4, một nhận xét dùng đạo hàm của $\sin$ và $\cos$.

::: note {for=teachers}
Mục 1 chứng minh công thức bằng quy nạp với $n \ge 0$, rồi chứng minh cho $n$ âm bằng quy tắc chia. Nhiều học sinh thử dùng công thức với $n = 1/2$, nên @pit:moivre-integer-only chỉ ra hai giá trị của một căn bậc hai, và Chương 10 trình bày đầy đủ về căn. Mục 2 và Mục 3 là phần luyện tập đại số, và lớp học có thể chọn một trong hai mục. Mục 4 đưa vào $e^{i\theta}$ bằng một định nghĩa, và nói rõ điều đó. Giới hạn của $(1 + i\pi/n)^n$ và vận tốc của $e^{it}$ là lý do để dùng ký hiệu này, không phải là chứng minh.
:::
