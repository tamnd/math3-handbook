---
title: Toán tử compact và định lý luân phiên Fredholm
source: content/N7-functional-analysis/09-compact-fredholm/index.md
source_hash: "516e3fd5"
translator: agent
reviewed_by: ""
---

N3 đã giải phương trình tích phân
$$ f(x) - \lambda \int_0^1 x y \, f(y) \, dy = 1 \qquad (0 \le x \le 1) $$
trong @ex:cmap-fredholm. Với mỗi $\lambda \ne 3$, phương trình có đúng một nghiệm liên tục, $f(x) = 1 + 3 \lambda x / (2 (3 - \lambda))$. Chuỗi Neumann chỉ tìm được nghiệm này khi $|\lambda| < 3$. @fig:fred-opening vẽ giá trị $f(1)$ theo $\lambda$. Giá trị này có một cực điểm tại $\lambda = 3$ và hữu hạn tại mọi điểm khác. Tại $\lambda = 3$, phương trình không có nghiệm.

::: figure fig:fred-opening {fig=n7-fred-opening width=0.95}
Giá trị $f(1) = 1 + 3 \lambda / (2 (3 - \lambda))$ của nghiệm theo $\lambda$. Dải tô màu là khoảng $|\lambda| < 3$, nơi chuỗi Neumann hội tụ. Nghiệm tồn tại ở cả hai phía của dải này, và chỉ điểm $\lambda = 3$ bị loại ra.
:::

Một hệ phương trình tuyến tính vuông cũng như vậy. Hoặc hệ có đúng một nghiệm với mỗi vế phải, hoặc hệ thuần nhất có một nghiệm khác không. Năm 1903, Fredholm chỉ ra rằng các phương trình tích phân với nhân liên tục tuân theo quy luật này. Năm 1918, Riesz tìm ra lý do: toán tử tích phân là compact. Chương này chứng minh quy luật đó cho mỗi toán tử compact trên một không gian Banach và mô tả phổ của một toán tử compact. Chương này cũng đo độ khuyết của một phương trình bằng chỉ số của một toán tử Fredholm. Tính compact cũng cho các điểm bất động của các ánh xạ phi tuyến, nhờ định lý Schauder.

## Mục tiêu

Sau chương này, bạn có thể:

- giải các phương trình tích phân với nhân có hạng hữu hạn, và xác định các giá trị $\lambda$ mà tại đó chúng có nghiệm;
- xác định một toán tử có compact hay không, bằng các xấp xỉ hạng hữu hạn, bằng dãy hoặc bằng hội tụ yếu;
- chứng minh rằng một toán tử compact có toán tử liên hợp Banach compact;
- chứng minh lý thuyết Riesz cho $z - T$ với $T$ compact và $z \ne 0$, và định lý luân phiên Fredholm;
- tìm phổ của một toán tử compact, và tính nó bằng số cho một toán tử tích phân;
- tính chỉ số của một toán tử Fredholm, và dùng tính ổn định của nó dưới các nhiễu compact;
- chứng minh định lý điểm bất động Schauder, và dùng nó để giải các phương trình tích phân và phương trình vi phân phi tuyến.

## Kiến thức cần có

Từ N3 bạn cần các toán tử compact (@def:asc-compact-operator, @thm:asc-integral-operator, @prop:asc-compact-limit) và định lý Arzelà-Ascoli (@thm:asc-arzela-ascoli). Bạn cũng cần bổ đề Riesz (@thm:nsp-riesz-lemma, @cor:nsp-compact-ball) và định lý điểm bất động Brouwer (@thm:cmap-brouwer). Từ tập sách này bạn cần các toán tử $V$, $K$, $S$, $S^*$ và $M$ của Chương 3, các linh hóa tử và các phần bù của Chương 4 và 5 (@prop:hahn-distance, @prop:hahn-finite-complemented, @thm:omap-bounded-inverse). Bạn cũng cần hội tụ yếu của Chương 7, cùng các toán tử liên hợp và phổ của Chương 8 (@def:sptr-banach-adjoint, @def:sptr-spectrum).

Trường vô hướng $\mathbb{K}$ là $\mathbb{R}$ hoặc $\mathbb{C}$. Mục 9.6 dùng vô hướng phức, như Chương 8 làm với phổ. Với vô hướng phức, các kết quả của Chương 4 mà ta dùng vẫn đúng nhờ @thm:hahn-complex. Trong chương này, $X$ và $Y$ là các không gian Banach, $T$ là một toán tử compact, và $T'$ là toán tử liên hợp Banach của nó. Chữ $A$ chỉ toán tử với nhân $x y$, và $K$ là toán tử của sợi dây, với nhân $\min(x, y) - x y$.
