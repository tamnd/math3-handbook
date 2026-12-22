---
title: "Mở rộng nguyên, tính đi lên và tính đi xuống"
source: content/A7-commutative-algebra/05-integral-extensions/index.md
source_hash: "c98792b5"
translator: agent
reviewed_by: ""
---

Số $\omega = (1 + \sqrt{-3})/2$ không thuộc $\mathbb{Z}[\sqrt{-3}]$, nhưng nó hành xử như một số nguyên. Nó là nghiệm của $x^2 - x + 1$, một đa thức monic có hệ số nguyên, cũng như $\sqrt{-3}$ là nghiệm của $x^2 + 3$. Vành $\mathbb{Z}[\omega]$ chứa $\mathbb{Z}[\sqrt{-3}]$ với chỉ số $2$ (@fig:intx-opening). A4 đã chỉ ra rằng sự phân tích duy nhất không đúng trong vành nhỏ hơn và đúng trong vành lớn hơn. Những số nào đáng được gọi là số nguyên, và các iđêan nguyên tố của vành lớn hơn trông như thế nào khi nhìn từ các iđêan nguyên tố của vành nhỏ hơn?

::: figure fig:intx-opening {fig=a7-intx-opening width=0.6}
Lưới $\mathbb{Z}[\omega]$ trong mặt phẳng phức, với $\omega = (1 + \sqrt{-3})/2$. Các chấm đặc tạo thành lưới con $\mathbb{Z}[\sqrt{-3}]$ có chỉ số $2$. Các chấm rỗng, chẳng hạn chính $\omega$, là các số $a + b\omega$ với $b$ lẻ.
:::

Câu trả lời của chương này là tính nguyên. Một phần tử là nguyên trên một vành khi nó là nghiệm của một đa thức monic trên vành đó. Các phần tử nguyên tạo thành một vành, và một miền nguyên là đóng nguyên khi nó đã chứa mọi phần tử nguyên của trường các thương của nó. Trên một mở rộng nguyên, các iđêan nguyên tố hành xử như với $\mathbb{Z} \subset \mathbb{Z}[i]$. Mọi iđêan nguyên tố đều có một iđêan nguyên tố nằm trên nó, và các xích nâng lên được theo chiều đi lên. Khi vành cơ sở đóng nguyên, chúng cũng nâng được theo chiều đi xuống. Vì thế hai vành có cùng số chiều.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một phần tử có nguyên hay không, bằng một đa thức monic hoặc bằng một môđun hữu hạn, và dùng mẹo định thức;
- tìm bao đóng nguyên của $\mathbb{Z}$ trong một trường bậc hai $\mathbb{Q}(\sqrt d)$, và của $k[x^2, x^3]$ trong $k(x)$;
- chứng minh rằng một miền phân tích duy nhất là đóng nguyên, và tính đóng nguyên là một tính chất địa phương;
- phát biểu và chứng minh tính nằm trên, tính đi lên, tính không so sánh được và tính đi xuống, rồi suy ra rằng một mở rộng nguyên bảo toàn số chiều;
- đọc các iđêan nguyên tố của $\mathbb{Z}[i]$ nằm trên $2$, $3$ và $5$ như một ví dụ của các định lý này;
- chứng minh rằng bao đóng nguyên trong một mở rộng tách được hữu hạn là một môđun hữu hạn, bằng dạng vết, và tính biệt thức của một vành bậc hai.

## Kiến thức cần có

Từ A4 bạn cần các [[quadratic-integer-ring|vành số nguyên bậc hai]] và [[ring-norm|chuẩn]] (Chương 3), cùng các [[unique-factorization-domain|miền phân tích duy nhất]] với các số nguyên tố Gauss (Chương 4). Bạn cũng cần các [[noetherian-module|môđun Noether]] (A4, Chương 11). Từ A4 bạn còn cần sự tồn tại của iđêan tối đại (Chương 2), sự phân tích duy nhất trong $k[x, y]$ (Chương 5) và định lý phần dư Trung Hoa (Chương 7). Dạng chuẩn Smith và các môđun con của môđun tự do lấy từ A4, Chương 9. Từ A5 bạn cần [[element-minimal-polynomial|đa thức tối tiểu]] và [[field-trace|vết của mở rộng]] (Chương 1), cùng các [[separable-extension|mở rộng tách được]] với [[primitive-element-theorem|định lý phần tử nguyên thủy]] (Chương 4). Từ A6 bạn cần định lý Cayley-Hamilton trên một vành giao hoán, cùng với [[adjugate|ma trận phụ hợp]] đứng sau nó (Chương 8), và tính khớp của phép địa phương hóa (Chương 7). Từ cuốn sách này bạn cần [[prime-spectrum|phổ]] và [[krull-dimension|chiều Krull]] (Chương 1), cùng [[ring-localization|phép địa phương hóa]] với các [[local-property|tính chất địa phương]] và các [[ring-map-fibre|thớ]] (Chương 2).
