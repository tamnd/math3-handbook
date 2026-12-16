---
title: Hệ tuyến tính hệ số hằng và hàm mũ ma trận
source: content/N4-ordinary-differential-equations/02-linear-systems/index.md
source_hash: "1df2c1c6"
translator: agent
reviewed_by: ""
---

Hai vật nặng bằng nhau treo trên hai lò xo giống nhau, và một lò xo yếu nối hai vật với nhau. Kéo vật thứ nhất xuống rồi thả ra. Vật thứ nhất dao động, biên độ của nó giảm dần trong khi vật thứ hai bắt đầu dao động. Sau một thời gian, vật thứ nhất gần như đứng yên còn vật thứ hai dao động hết biên độ. Rồi chuyển động truyền ngược lại. @fig:lsys-opening vẽ vị trí của hai vật theo thời gian. Hệ này tuyến tính: mỗi gia tốc là một tổ hợp cố định của các vị trí. Một phép đổi biến biến nó thành hai lò xo không tương tác với nhau, ứng với tổng và hiệu của các vị trí, với các tần số hơi khác nhau. Sự trao đổi chậm của chuyển động chính là hiệu của hai tần số.

::: figure fig:lsys-opening {fig=n4-lsys-opening width=0.9}
Hai vật nặng nối với nhau bằng một lò xo yếu, với $x_1'' = -x_1 + 0.1(x_2 - x_1)$ và $x_2'' = -x_2 - 0.1(x_2 - x_1)$. Tại $t = 0$, vật thứ nhất ở vị trí $1$ và vật thứ hai ở vị trí $0$, cả hai đều đứng yên. (a) Vị trí $x_1$ của vật thứ nhất. (b) Vị trí $x_2$ của vật thứ hai. Các đường nét đứt là các đường bao $\pm\cos(\delta t)$ và $\pm\sin(\delta t)$ với $\delta = (\sqrt{1.2} - 1)/2$.
:::

Chương này giải mọi hệ tuyến tính $\mathbf{x}' = A\mathbf{x} + \mathbf{b}(t)$ với ma trận hằng $A$. A1 và A2 đã cho các công cụ: hàm mũ $e^{tA}$, các trị riêng và dạng Jordan. Ở đây chúng trở thành một lý thuyết về phương trình vi phân. Hàm mũ giải hệ khi không có số hạng cưỡng bức, và một tích phân với $e^{(t - s)A}$ thêm phần cưỡng bức vào. Trong mặt phẳng, vết và định thức của $A$ quyết định bức tranh của mọi nghiệm. Một phương trình cấp $n$ hệ số hằng thực chất là một hệ, nên các nghiệm của nó là tổng của các số hạng $t^k e^{\lambda t}$, và một lực tuần hoàn có tần số gần một tần số riêng gây ra cộng hưởng. Biến đổi Laplace biến cùng các bài toán đó thành đại số.

Các hệ tuyến tính cũng là bước đầu tiên để nghiên cứu các hệ phi tuyến. Gần một điểm cân bằng, một hệ phi tuyến trông giống phần tuyến tính của nó, và Chương 9 chỉ ra khi nào các bức tranh của chương này mô tả được nó.

## Mục tiêu

Sau chương này bạn có thể:

- viết một phương trình cấp $n$ thành một hệ cấp một, và lập các hệ của lò xo, mạch điện và các vật nặng ghép nối;
- chứng minh rằng $e^{tA}\mathbf{x}_0$ là nghiệm duy nhất của $\mathbf{x}' = A\mathbf{x}$ với $\mathbf{x}(0) = \mathbf{x}_0$;
- tính $e^{tA}$ từ các vectơ riêng, từ dạng Jordan, và bằng phương pháp Putzer;
- vẽ chân dung pha của một hệ phẳng và đọc ra loại của nó từ vết và định thức;
- giải một hệ có cưỡng bức bằng biến thiên hằng số, và tìm phản ứng của nó với một lực bậc thang và một lực tuần hoàn;
- viết nghiệm tổng quát của một phương trình tuyến tính cấp $n$, tìm một nghiệm riêng bằng hệ số bất định, và tính đường cong cộng hưởng của một lò xo;
- giải một bài toán giá trị ban đầu bằng biến đổi Laplace.

## Kiến thức cần có

Từ A1, Chương 9, bạn cần hàm mũ ma trận và các tính chất đầu tiên của nó (@def:matrix-exponential, @thm:exp-diagonal, @thm:linear-ode), và phép thử ổn định bằng vết và định thức (@cor:dyn-trace-det). Từ A2, bạn cần định lý Cayley-Hamilton (@thm:minp-cayley-hamilton), hàm mũ của một khối Jordan (@thm:jor-exp-block) và dạng Jordan thực (@thm:jor-real). Từ N1, bạn cần tích Cauchy của các chuỗi hội tụ tuyệt đối (@thm:cauchy-product) và tích phân suy rộng, và từ N2, định lý Fubini (@thm:fubini-region). Từ N3, bạn cần sự kiện không gian các ma trận với chuẩn toán tử là đầy đủ. Chương 1 đã cho các nghiệm của phương trình tuyến tính cấp một, đó là trường hợp $n = 1$.
