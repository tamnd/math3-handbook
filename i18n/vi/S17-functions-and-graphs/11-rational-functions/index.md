---
title: "Hàm phân thức và đường tiệm cận"
source: content/S17-functions-and-graphs/11-rational-functions/index.md
source_hash: "fdb0ddaa"
translator: agent
reviewed_by: ""
---

Một bể chứa 100 lít nước sạch. Từ thời điểm $t = 0$, nước muối có 30 gam muối trong mỗi lít chảy vào bể với tốc độ 5 lít mỗi phút, và bể không bị tràn. Sau $t$ phút, bể chứa $100 + 5t$ lít nước và $30 \cdot 5t = 150t$ gam muối. Vậy nồng độ tính bằng gam trên lít là
$$ c(t) = \frac{150t}{100 + 5t} = \frac{30t}{t + 20}. $$
Lúc đầu nồng độ bằng 0. Nồng độ không bao giờ đạt tới 30, nồng độ của nước chảy vào, nhưng nó tiến gần tới 30 bao nhiêu cũng được. @fig:rfn-opening cho thấy đồ thị với các thời điểm của bài toán và với mọi số $t$.

::: figure fig:rfn-opening {fig=s17-rfn-opening width=1}
(a) Nồng độ $c(t) = \frac{30t}{t + 20}$ với $0 \le t \le 200$. Đồ thị đi lên từ 0 và tiến gần tới đường nét chấm $c = 30$. (b) Cùng công thức đó với mọi $t \ne -20$. Một nhánh thứ hai xuất hiện ở bên trái, và cả hai nhánh đều tiến gần tới các đường nét chấm $c = 30$ và $t = -20$.
:::

Hàm số $c$ là thương của hai đa thức. Những hàm số như vậy là các hàm phân thức. Đồ thị của chúng có những đặc điểm mà đồ thị của đa thức không có. Tại nơi mẫu số bằng 0, đồ thị có thể chạy lên hoặc chạy xuống dọc theo một đường thẳng đứng, hoặc có thể thiếu đúng một điểm. Ở xa gốc tọa độ, đồ thị có thể tiến gần tới một đường thẳng nằm ngang hoặc một đường thẳng xiên. Những đường thẳng này là các đường tiệm cận của đồ thị. Trong chương này ta tìm chúng từ công thức, chứng minh rằng chúng có đúng dáng điệu như hình vẽ cho thấy, và vẽ phác đồ thị của các hàm phân thức.

::: note {for=teachers}
Mục 1 định nghĩa hàm phân thức và nghiên cứu $\frac1x$, $\frac{1}{x^2}$ cùng các đường cong được dịch chuyển $\frac{ax + b}{cx + d}$. Mục 2 chứng minh rằng một nghiệm của mẫu số mà không là nghiệm của tử số cho một tiệm cận đứng, và xét các điểm bị khuyết. Mục 3 chứng minh ba trường hợp của tiệm cận ngang theo các bậc, với cận @prop:pdiv-proper-small của Chương 7. Mục 4 làm điều tương tự cho tiệm cận xiên và chứng minh rằng đường tiệm cận là duy nhất. Mục 5 gộp các sự kiện lại thành một phương pháp vẽ phác. Từ “giới hạn” không được dùng; các định nghĩa được viết bằng bất đẳng thức, và N1 biến chúng thành giới hạn.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tìm tập xác định, các giao điểm với hai trục và các điểm bị khuyết của một hàm phân thức;
2. tìm các tiệm cận đứng và cho biết ở bên nào đồ thị đi lên, ở bên nào đồ thị đi xuống;
3. tìm tiệm cận ngang hoặc tiệm cận xiên từ các bậc và bằng phép chia, và cho biết đồ thị nằm ở phía nào của nó;
4. lập bảng xét dấu của một hàm phân thức và vẽ phác đồ thị của nó;
5. dùng đồ thị của một hàm phân thức trong những bài toán như bài toán cái bể.

## Kiến thức cần có

Từ Chương 1 bạn cần tập xác định tự nhiên (@def:dom-natural). Từ Chương 2 và Chương 3 bạn cần các đồ thị được dịch chuyển (@thm:tr-combined) và tính đối xứng qua một điểm (@thm:eo-centre). Từ Chương 7 bạn cần định lý về phép chia (@thm:pdiv-division), cách viết thành một đa thức cộng với một phân thức thực sự (@prop:pdiv-fraction), cận cho phân thức thực sự (@prop:pdiv-proper-small) và các nghiệm chung (@prop:pdiv-common-roots). Từ Chương 10 bạn cần bội của nghiệm, dấu của một đa thức ở gần một điểm (@lem:pgr-near) và bảng xét dấu (@thm:pgr-sign-between).
