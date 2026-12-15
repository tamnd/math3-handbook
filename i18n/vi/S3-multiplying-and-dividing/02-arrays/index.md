---
title: Mảng
source: content/S3-multiplying-and-dividing/02-arrays/index.md
source_hash: "b5fb83ff"
translator: agent
reviewed_by: ""
---

Cả lớp xếp ghế cho một buổi biểu diễn. Lan xếp ghế thành hàng: 3 hàng, mỗi hàng 5 cái ghế, như trong @fig:arr-opening. Ben hỏi: “Có bao nhiêu cái ghế?” Lan không đếm từng cái một. Bạn ấy nhìn các hàng. “Mỗi hàng là một nhóm 5. Có 3 hàng. Vậy tớ đếm 5, 10, 15.”

::: figure fig:arr-opening {fig=s3-arr-opening width=0.8}
Ghế cho buổi biểu diễn: 3 hàng, mỗi hàng 5 cái ghế.
:::

Đồ vật xếp thành hàng và cột thì dễ đếm, vì mỗi hàng là một nhóm bằng nhau. Trong chương này bạn học cách nhìn ra các hàng và các cột, và viết chúng thành một phép nhân.

## Mục tiêu

Trong chương này bạn học cách:

- phân biệt một mảng với các đồ vật không xếp thành hàng và cột;
- viết một mảng thành một phép nhân, và tìm xem có tất cả bao nhiêu;
- đếm một mảng theo hàng và theo cột;
- xếp các mảng từ các vật để đếm mà bạn có;
- vẽ các mảng ô vuông trên giấy kẻ ô vuông.

## Trước khi bắt đầu

Bạn biết các nhóm bằng nhau (@sec:same-size-groups), và bạn biết viết chúng bằng dấu nhân (@sec:times-sign). Bạn biết đếm cách để tìm một tích (@sec:count-the-groups).

::: note {for=parents}
Một mảng là các nhóm bằng nhau xếp thành các hàng và các cột thẳng. Đó là hình ảnh tốt nhất của phép nhân, và cuốn sách dùng nó nhiều lần. Nó quay lại với bảng cửu chương, với quy tắc đổi chỗ ở Chương 4, với các số lớn ở Chương 8 và với diện tích ở Chương 9. Ở đây, “3 hàng, mỗi hàng 5” là $3 \times 5$: số hàng đứng trước. Các lỗi thường gặp là đếm số hàng và số cột như thể chúng là chính các đồ vật, và đếm một góc hai lần. Cách giúp trẻ: tìm các mảng ở nhà (hộp trứng, cửa sổ, khay nướng bánh, thanh sô-cô-la) và hỏi “Có mấy hàng? Mỗi hàng có mấy cái?”
:::
