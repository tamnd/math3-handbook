---
title: Các mẫu lớn dần
source: content/S8-patterns-rules-and-data/02-growing-patterns/01-grw-steps.md
source_hash: "955f3d59"
translator: agent
reviewed_by: ""
---

Hãy nhìn lại các hình chữ thập trong @fig:grw-opening. Bước 1 có 5 viên gạch. Bước 2 có 9 viên gạch, và bước 3 có 13 viên gạch. Để tạo bước tiếp theo, Lan đặt thêm một viên gạch vào cuối mỗi nhánh. Một mẫu trong đó mỗi bước được xếp từ bước trước nó bằng cách thêm vật vào là một **mẫu tăng dần**. Số của một bước, 1, 2, 3 và cứ thế, là số thứ tự của bước đó.

::: example ex:grw-next-cross (Hình chữ thập tiếp theo)
Bước 4 có các nhánh gồm 4 viên gạch. Nó có $13 + 4 = 17$ viên gạch, vì mỗi nhánh trong 4 nhánh được thêm một viên.
:::

Các mẫu bằng chấm cũng lớn dần. @fig:grw-dots cho thấy các hình góc của Kim. Mỗi hình góc có một chấm ở góc và hai nhánh chấm.

::: figure fig:grw-dots {fig=s8-grw-dots width=1}
Các hình góc bằng chấm của Kim, từ bước 1 đến bước 4. Mỗi bước có thêm một chấm trên mỗi nhánh.
:::

::: example ex:grw-corners (Các hình góc của Kim)
Bước 1 có 3 chấm, bước 2 có 5 chấm, bước 3 có 7 chấm và bước 4 có 9 chấm. Mỗi bước thêm một chấm vào mỗi nhánh trong 2 nhánh, nên số chấm tăng 2. Bước 5 có 11 chấm.
:::

Số đếm của một mẫu tăng dần tạo thành một dãy. Các hình chữ thập của Lan cho 5, 9, 13, 17, và dãy nhảy theo bước 4. Các hình góc của Kim cho 3, 5, 7, 9, và dãy nhảy theo bước 2. Mỗi bước thêm một vật vào mỗi nhánh, nên bước nhảy là số nhánh.

::: example ex:grw-not-growing (Không phải một mẫu tăng dần)
Ben xếp gạch: sẫm, nhạt, sẫm, nhạt, sẫm, nhạt. Mẫu này lặp lại. Nó không lớn dần, vì không có bước nào lớn hơn bước trước nó.
:::

::: pitfall pit:grw-one-more (Thêm một vào mỗi nhánh)
Ben xếp bước 4 của các hình chữ thập bằng 14 viên gạch. Bạn ấy chỉ thêm một viên gạch vào một nhánh. Nhánh nào cũng phải lớn thêm, nên bước 4 cần nhiều hơn bước 3 là 4 viên gạch, chứ không phải 1 viên.
:::

::: check chk:grw-steps
1. Hãy vẽ bước 5 của các hình chữ thập của Lan. Nó có bao nhiêu viên gạch?
2. Bước 6 của các hình góc của Kim có bao nhiêu chấm?
3. Một mẫu có 3 nhánh, mỗi bước mỗi nhánh lớn thêm một chấm, và không có chấm ở giữa. Bước 1 có 3 chấm. Bước 4 có bao nhiêu chấm?
:::
