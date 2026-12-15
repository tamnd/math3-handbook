---
title: Mọi đa thức đều có nghiệm
source: content/S23-vectors-and-complex-numbers/11-every-polynomial/index.md
source_hash: "54c7ce46"
translator: agent
reviewed_by: ""
---

Đồ thị thực của $y = x^3 - x + 1$ cắt trục $x$ một lần, nên phương trình $x^3 - x + 1 = 0$ có một nghiệm thực. Trên tập số phức, phương trình này có ba nghiệm (@fig:fta-opening). Chương này cho thấy con số đó không phải ngẫu nhiên: một đa thức bậc $n$ có $n$ nghiệm phức, nếu ta đếm chúng một cách cẩn thận.

::: figure fig:fta-opening {fig=s23-fta-opening width=0.95}
(a) Đồ thị của $y = x^3 - x + 1$ cắt trục $x$ tại một điểm, gần $-1.32$. (b) Trong mặt phẳng phức, đa thức có ba nghiệm: nghiệm thực và hai nghiệm liên hợp gần $0.66 \pm 0.56\,i$.
:::

Chương 10 đã giải $z^n = w$ và tìm được $n$ nghiệm. Định lý cơ bản của đại số nói rằng mọi phương trình đa thức với hệ số phức đều có nghiệm trong $\mathbb{C}$. Vậy số phức là loại số cuối cùng ta cần cho các phương trình đa thức. Khi đó, nhờ định lý về nghiệm và nhân tử, đa thức tách thành $n$ nhân tử bậc $1$, và các hệ số trở thành tổng và tích của các nghiệm.

## Mục tiêu

Học xong chương này, bạn có thể:

1. dùng định lý về nghiệm và nhân tử để tìm các nhân tử của một đa thức từ các nghiệm của nó, và tìm các nghiệm từ các nhân tử;
2. phát biểu định lý cơ bản của đại số, và viết một đa thức thành tích của các nhân tử bậc $1$;
3. dùng các nghiệm liên hợp để phân tích một đa thức hệ số thực thành tích các nhân tử thực bậc $1$ và bậc $2$;
4. giải thích bằng số vòng quấn vì sao mọi đa thức đều có nghiệm, và chỉ ra những bước nào của chứng minh cần đến các tập sau;
5. dùng hệ thức Vieta để tính tổng và tích các nghiệm mà không cần tìm các nghiệm.

## Kiến thức cần có

Bạn cần Chương 6 đến Chương 10: các phép tính với số phức, [[complex-conjugate|số phức liên hợp]], [[modulus|môđun]] và bất đẳng thức tam giác $|u + v| \le |u| + |v|$, [[argument|acgumen]], [[polar-form|dạng lượng giác]], [[de-moivre-formula|công thức De Moivre]], và các căn bậc $n$ của Chương 10. Từ các tập trước, bạn cần đa thức với hệ số thực, công thức nghiệm của phương trình bậc hai, và tổng, tích các nghiệm của phương trình bậc hai.

::: note {for=teachers}
Mục 1 chứng minh định lý về nghiệm và nhân tử trên $\mathbb{C}$ chỉ bằng một đẳng thức, nên không cần phép chia đa thức. Mục 2 phát biểu định lý cơ bản và rút ra các hệ quả. Mục 3 trình bày lập luận về số vòng quấn với hai chỗ hổng được nói thẳng ra, và @rem:fta-gaps chỉ rõ hai chỗ đó. Đừng bỏ qua mục này: các hình vẽ của @fig:fta-winding là lý do để tin vào định lý. Mục 4 mở rộng tổng và tích các nghiệm cho mọi bậc. Một lỗi hay gặp là dấu của nhân tử (@pit:fta-factor-sign). Một lỗi khác là dùng nghiệm liên hợp cho một đa thức có hệ số không thực (@pit:fta-real-coefficients).
:::
