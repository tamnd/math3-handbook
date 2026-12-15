---
title: "Biến đổi đồ thị: tịnh tiến, co giãn và đối xứng"
source: content/S17-functions-and-graphs/02-moving-graphs/index.md
source_hash: "938a233f"
translator: agent
reviewed_by: ""
---

Một quả bóng được ném lên từ mặt đất, và một quả bóng thứ hai được ném theo cùng cách từ một ban công cao 15 m. Hai đồ thị độ cao có cùng một hình dạng. Đồ thị thứ hai là đồ thị thứ nhất được dịch lên trên 15 m. Hai người đi xe đạp đi với cùng một tốc độ, và người thứ hai xuất phát muộn hơn 3 giây và lùi sau 10 m. Đồ thị quãng đường của người thứ hai là đồ thị thứ nhất được dịch sang phải 3 đơn vị và xuống dưới 10 đơn vị. @fig:tr-opening cho thấy cả hai hình.

::: figure fig:tr-opening {fig=s17-tr-opening width=1}
(a) Độ cao của một quả bóng được ném từ mặt đất (nét liền) và của một quả bóng được ném theo cùng cách từ độ cao 15 m (nét đứt). (b) Quãng đường của một người đi xe đạp (nét liền) và của một người bạn xuất phát muộn hơn 3 giây và lùi sau 10 m (nét đứt). Trong mỗi hình, đồ thị thứ hai là một bản sao đã dịch chuyển của đồ thị thứ nhất.
:::

Một thay đổi nhỏ trong công thức thường cho một phép biến đổi đơn giản của đồ thị. Cộng một số vào đầu ra, và đồ thị dịch lên hoặc xuống. Cộng một số vào đầu vào, và đồ thị dịch sang trái hoặc sang phải. Nhân đầu ra hoặc đầu vào với một số, và đồ thị bị kéo giãn hoặc co lại. Đổi một dấu, và đồ thị được lấy đối xứng qua một trục. Với các phép biến đổi này, ta có thể vẽ một đồ thị mới từ một đồ thị đã biết. Một hình vẽ của $y = x^2$ cho ta hình vẽ của mọi parabol, và một hình vẽ của $y = \frac1x$ cho ta hình vẽ của nhiều phân thức.

Các phép biến đổi đầu vào có một điều bất ngờ. Đồ thị của $f(x - 3)$ dịch sang phải 3 đơn vị, và đồ thị của $f(2x)$ trở nên hẹp hơn. Trong chương này, ta chứng minh từng quy tắc, để điều bất ngờ này có một lý do rõ ràng. Ta cũng học thứ tự của nhiều phép biến đổi liên tiếp.

::: note {for=teachers}
Mục 1 chứng minh phép tịnh tiến theo phương thẳng đứng và giới thiệu hàm số $f$ có đồ thị là đường gấp khúc mà cả chương sẽ biến đổi. Mục 2 chứng minh phép tịnh tiến theo phương ngang; hãy dành thời gian cho lý do của dấu, với phép thử “hàm số mới làm ở đâu điều mà $f$ làm tại 0?”. Mục 3 xét hai phép co giãn và cho thấy rằng với các lũy thừa, chúng trùng nhau. Mục 4 xét hai phép đối xứng và phép quay nửa vòng, chuẩn bị cho hàm số chẵn và hàm số lẻ của Chương 3. Mục 5 chứng minh một định lý cho $a f(b(x - h)) + k$ và rút ra thứ tự của các phép biến đổi từ đó. Lỗi đọc $f(2x - 6)$ thành một phép tịnh tiến 6 đơn vị là lỗi thường gặp nhất của chương.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. vẽ đồ thị của $f(x) + k$ và $f(x - h)$ từ đồ thị của $f$, và giải thích hướng của mỗi phép tịnh tiến;
2. vẽ đồ thị của $a f(x)$ và $f(bx)$, và tìm tập xác định và tập giá trị của chúng;
3. vẽ ảnh của một đồ thị qua trục $x$ và qua trục $y$, và nhận ra phép quay nửa vòng $-f(-x)$;
4. mô tả đồ thị của $a f(b(x - h)) + k$ bằng các phép biến đổi đồ thị của $f$, theo đúng thứ tự;
5. dùng các phép biến đổi này để vẽ nhanh parabol, căn bậc hai và các phân thức đơn giản.

## Kiến thức cần có

Từ Chương 1, bạn cần đồ thị của một hàm số (@def:dom-graph), tập xác định và tập giá trị, và ký hiệu khoảng. Từ S15, bạn cần dạng đỉnh của một parabol (@def:par-vertex-form) và đồ thị của nó (@prop:par-vertex-form), đồ thị của $y = ax^2$ (@prop:par-ax2), và căn bậc hai. Từ S14, Chương 3, bạn cần đồ thị của $y = mx + b$.
