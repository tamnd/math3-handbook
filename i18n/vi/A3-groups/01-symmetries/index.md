---
title: Phép đối xứng và các tiên đề của nhóm
source: content/A3-groups/01-symmetries/index.md
source_hash: "ca19f5dd"
translator: agent
reviewed_by: ""
---

Đặt một hình vuông bằng giấy vào một lỗ hình vuông, nhấc nó lên rồi đặt lại. Bạn làm được điều này theo tám cách: bốn lần xoay, và bốn lần lật qua một trục. @fig:grp-opening vẽ cả tám cách. Thực hiện một bước rồi một bước khác, và kết quả lại là một trong tám bước đó. Mọi bước đều có thể được hoàn tác bằng một bước khác, và bước không làm gì cả là một trong số chúng. Ba sự kiện này, cùng với quy tắc rằng thứ tự đặt ngoặc trong một chuỗi các bước không quan trọng, là các tiên đề của một nhóm.

::: figure fig:grp-opening {fig=a3-grp-opening width=0.95}
Tám phép đối xứng của một hình vuông. Các vị trí 1 đến 4 được cố định, ngược chiều kim đồng hồ từ góc trên bên phải, và mỗi hình vuông cho thấy đỉnh nào nằm ở mỗi vị trí sau bước đó. Hàng trên chứa các phép quay $e$, $r$, $r^2$, $r^3$ một góc $0$, $90$, $180$ và $270$ độ. Hàng dưới chứa bốn phép phản xạ, mỗi phép có trục vẽ nét đứt. Tích $r^k s$ có nghĩa là trước hết $s$, rồi đến $r^k$.
:::

Cùng các tiên đề đó đúng cho các số nguyên với phép cộng, cho các phần tử khả nghịch modulo $n$ với phép nhân, cho các ma trận khả nghịch của A1, và cho các cách xáo trộn một tập gồm $n$ đồ vật. Một định lý được chứng minh từ các tiên đề đúng ở tất cả những nơi này cùng lúc. Đó là lý do để nghiên cứu nhóm. Bảng của các nhóm nhỏ cũng là một nguồn các quy luật mà bạn có thể tính bằng một chương trình ngắn rồi chứng minh.

Chương này bắt đầu với các phép đối xứng của một hình vuông, một tam giác và một bông tuyết, và phát biểu các tiên đề. Sau đó nó tập hợp các nhóm số và nhóm ma trận, các nhóm nhị diện của các đa giác đều, và các nhóm đối xứng của các hoán vị. Nó định nghĩa cấp của một phần tử, và kết thúc với các đẳng cấu, cho biết khi nào hai nhóm là cùng một nhóm dưới những cái tên khác nhau.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các phép đối xứng của một đa giác đều, hợp thành chúng, và viết bảng của chúng;
- kiểm tra một tập với một phép toán có phải là một nhóm hay không, và dùng luật giản ước và quy tắc $(ab)^{-1} = b^{-1}a^{-1}$;
- tính toán trong $\mathbb{Z}/n$, trong nhóm các phần tử khả nghịch $U(n)$, trong $GL_n(F)$ và trong nhóm nhị diện $D_n$;
- nhân các hoán vị viết theo ký hiệu chu trình từ phải sang trái, và tìm cấp và nghịch đảo của chúng;
- tìm cấp của một phần tử và của các lũy thừa của nó;
- chứng minh rằng hai nhóm đẳng cấu bằng một phép đổi tên, và chứng minh rằng chúng không đẳng cấu bằng một bất biến.

## Kiến thức cần có

Từ tập sách đi kèm về chứng minh, bạn cần [[function|hàm số]], [[composition]], [[bijective|song ánh]] và [[inverse-function|hàm ngược]] (Chương 5), [[equivalence-relation|quan hệ tương đương]] (Chương 6), [[strong-induction|quy nạp mạnh]] (Chương 7), [[greatest-common-divisor|ước chung lớn nhất]] và [[least-common-multiple|bội chung nhỏ nhất]] (Chương 8), và [[residue-class|lớp đồng dư]], [[modular-inverse|nghịch đảo modulo n]] và [[euler-phi|hàm phi Euler]] (Chương 9). Từ A1 bạn cần [[matrix-product|tích các ma trận]] và [[inverse-matrix|ma trận nghịch đảo]] (Chương 3), [[determinant]] (Chương 7) và [[orthogonal-matrix|ma trận trực giao]] (Chương 10). @sec:grp-examples dùng số phức và căn của đơn vị từ tập sách phổ thông về vectơ và số phức (S23, Chương 6 và 11).
