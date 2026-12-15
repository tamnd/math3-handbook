---
title: "Đối xứng: hàm số chẵn và hàm số lẻ"
source: content/S17-functions-and-graphs/03-symmetry/index.md
source_hash: "31fe5c34"
translator: agent
reviewed_by: ""
---

Nhiều đồ thị có một tính đối xứng. Parabol $y = x^2$ có một trục đối xứng, đó là trục $y$. Đường cong $y = x^3$ có một tâm đối xứng, đó là gốc tọa độ: phép quay nửa vòng quanh nó biến đường cong thành chính nó. @fig:eo-opening cho thấy cả hai. Một tính đối xứng của đồ thị là một sự thật về công thức. Quy tắc $(-x)^2 = x^2$ cho trục đối xứng, và quy tắc $(-x)^3 = -x^3$ cho tâm đối xứng.

::: figure fig:eo-opening {fig=s17-eo-opening width=1}
(a) Parabol $y = x^2$ và cặp điểm đối xứng $(-2, 4)$ và $(2, 4)$. (b) Đường cong $y = x^3$ và cặp điểm $(-1.5, -3.375)$ và $(1.5, 3.375)$, đối xứng qua gốc tọa độ.
:::

Trong Chương 2, ta đã biến đổi đồ thị bằng phép đối xứng qua trục $y$ và bằng phép quay nửa vòng quanh gốc tọa độ. Trong chương này, ta nghiên cứu những đồ thị không thay đổi qua các phép biến đổi này. Các hàm số của chúng là các hàm số chẵn và các hàm số lẻ. Một tính đối xứng giảm một nửa công việc: ta vẽ một nửa đồ thị, và tính đối xứng cho ta nửa còn lại. Nó cũng cho ta những cách kiểm tra lỗi nhanh.

Ta cũng thấy rằng mọi hàm số có tập xác định đối xứng là tổng của một hàm số chẵn và một hàm số lẻ. Ở cuối chương, ta tìm những trục đối xứng là các đường thẳng đứng khác, và những tâm đối xứng là các điểm khác. Ta chứng minh rằng mọi hàm số bậc ba đều có một tâm đối xứng.

::: note {for=teachers}
Mục 1 định nghĩa tập xác định đối xứng và hàm số chẵn, và chứng minh rằng tính chẵn là tính đối xứng qua trục của đồ thị. Mục 2 làm điều tương tự cho hàm số lẻ và phép quay nửa vòng, và chứng minh $f(0) = 0$. Mục 3 đưa ra các quy tắc về dấu cho tổng và tích và tính chẵn lẻ của đa thức; mệnh đề đảo cho đa thức được để lại tới Chương 8. Mục 4 chứng minh cách tách thành phần chẵn và phần lẻ cùng tính duy nhất của nó; phần suy luận trước định lí là một mẫu tốt cho cách làm “tìm đáp số, rồi chứng minh nó”. Mục 5 dịch chuyển trục đối xứng và tâm đối xứng bằng Chương 2 và chứng minh rằng mọi hàm số bậc ba đều có một tâm đối xứng. Hãy đòi hỏi các chứng minh với một $x$ tùy ý; một cặp điểm không chứng minh được điều gì.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. quyết định một hàm số là chẵn, lẻ hay không chẵn không lẻ, bằng một chứng minh hoặc bằng một phản ví dụ;
2. giải thích tính đối xứng của đồ thị của một hàm số chẵn và của một hàm số lẻ, và dùng nó để vẽ đồ thị;
3. dùng các quy tắc cho tổng, tích và thương, và tính chẵn lẻ của các số mũ của một đa thức;
4. tách một hàm số có tập xác định đối xứng thành phần chẵn và phần lẻ của nó;
5. tìm một trục đối xứng thẳng đứng hoặc một tâm đối xứng của một đồ thị, và tâm đối xứng của mọi hàm số bậc ba.

## Kiến thức cần có

Từ Chương 1, bạn cần hàm số, tập xác định và đồ thị. Từ Chương 2, bạn cần phép đối xứng qua trục $y$ (@thm:tr-mirror-y), phép quay nửa vòng $-f(-x)$, và các phép tịnh tiến (@thm:tr-horizontal và @prop:tr-shifts-commute). Từ S15, bạn cần trục đối xứng của một parabol (@thm:par-vertex) và khai triển của $(a + b)^3$.
