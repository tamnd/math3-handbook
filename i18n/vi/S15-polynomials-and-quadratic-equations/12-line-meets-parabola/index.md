---
title: "Đường thẳng gặp parabol: hệ phương trình có một phương trình bậc hai"
source: content/S15-polynomials-and-quadratic-equations/12-line-meets-parabola/index.md
source_hash: "896a3f84"
translator: agent
reviewed_by: ""
---

Một quả bóng rời tay ở độ cao 2 m. Nó bay theo đường $y = 2 + x - 0.1x^2$, trong đó $x$ là khoảng cách dọc theo mặt đất và $y$ là độ cao, cả hai tính bằng mét. Một mặt dốc thẳng bắt đầu ở chân người ném và đi lên theo đường thẳng $y = 0.4x + 0.4$. Quả bóng chạm mặt dốc ở đâu?

Tại điểm chạm, quả bóng và mặt dốc có cùng độ cao với cùng một $x$. Vậy ta cần các số $x$ và $y$ thỏa mãn đồng thời cả hai phương trình:
$$ 2 + x - 0.1x^2 = 0.4x + 0.4. $$
Nhân với $-10$ và chuyển mọi hạng tử về một vế: $x^2 - 6x - 16 = 0$, tức là $(x - 8)(x + 2) = 0$. Các nghiệm là $8$ và $-2$. Mặt dốc bắt đầu tại $x = 0$, nên nghiệm $-2$ không phải là một điểm của mặt dốc. Quả bóng chạm mặt dốc tại $x = 8$, ở độ cao $0.4 \cdot 8 + 0.4 = 3.6$ m (@fig:sys-opening).

::: figure fig:sys-opening {fig=s15-sys-opening width=0.8}
Đường bay $y = 2 + x - 0.1x^2$ của quả bóng và mặt dốc $y = 0.4x + 0.4$ với $x \ge 0$. Chúng gặp nhau tại $(8, 3.6)$. Các phần nét đứt kéo dài cả hai đồ thị sang trái. Ở đó chúng gặp nhau lần thứ hai, tại $(-2, -0.4)$, nhưng điểm này không nằm trên mặt dốc.
:::

Trong S14 bạn đã giải các hệ gồm hai phương trình bậc nhất. Mỗi phương trình là một đường thẳng, và nghiệm là điểm mà các đường thẳng gặp nhau. Trong chương này một trong hai phương trình là phương trình bậc hai. Phương pháp thế của S14 vẫn dùng được, và nó cho một phương trình bậc hai. Biệt thức của phương trình này cho biết đường thẳng và parabol có bao nhiêu điểm chung. Khi có đúng một điểm chung, đường thẳng tiếp xúc với parabol: nó là một tiếp tuyến. Với hệ thức Vi-ét của Chương 11 ta cũng giải các hệ như $x + y = 5$, $xy = 6$.

::: note {for=teachers}
Mục 1 giải các hệ gồm một phương trình bậc nhất và một phương trình bậc hai bằng phương pháp thế. Mục 2 đếm các điểm chung của một đường thẳng và một parabol bằng biệt thức. Mục 3 định nghĩa tiếp tuyến của một parabol là một đường thẳng có đúng một điểm chung với parabol và không song song với trục, rồi tìm hệ số góc của nó từ nghiệm kép. Mục 4 giải các hệ đối xứng bằng tổng và tích. Mục 5 tìm giao điểm của hai parabol. Chương này dùng mọi công cụ của cuốn sách, nên nó cũng là một phần ôn tập. Các lỗi thường gặp là tìm $x$ mà quên $y$, tính $y$ từ phương trình sai, và bỏ mất nghiệm thứ hai $(y, x)$ của một hệ đối xứng. Tiếp tuyến chuẩn bị cho đạo hàm của N1; ở đây ta tìm nó chỉ bằng đại số.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. giải một hệ gồm một phương trình bậc nhất và một phương trình bậc hai bằng phương pháp thế, và kiểm tra các nghiệm trong cả hai phương trình;
2. dùng biệt thức để biết một đường thẳng cắt một parabol tại hai điểm, tại một điểm hay không cắt;
3. tìm tiếp tuyến của một parabol tại một điểm cho trước, và các tiếp tuyến đi qua một điểm cho trước;
4. giải các hệ đối xứng theo $x + y$ và $xy$ bằng hệ thức Vi-ét;
5. tìm các điểm chung của hai parabol, và của một đường thẳng và một đường tròn $x^2 + y^2 = r^2$.

## Kiến thức cần có

Từ S14 bạn cần các đường thẳng $y = mx + n$ với hệ số góc $m$, và phương pháp thế cho một hệ gồm hai phương trình bậc nhất (S14, Chương 3 và 7). Từ Chương 6 bạn cần tính chất tích bằng không (@thm:zp-zero-product) và sự kiện một phương trình bậc hai có nhiều nhất hai nghiệm (@prop:zp-at-most-two). Từ Chương 8 bạn cần biệt thức và số nghiệm (@thm:qf-discriminant) và nghiệm kép (@def:qf-double-root). Từ Chương 9 bạn cần parabol (@def:par-parabola). Từ Chương 11 bạn cần các số có tổng và tích cho trước (@prop:vieta-converse).
