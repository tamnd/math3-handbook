---
title: "Giải hệ bằng phương pháp cộng đại số"
source: content/S14-linear-functions/08-elimination-method/index.md
source_hash: "8cbe36a6"
translator: agent
reviewed_by: ""
---

Hai số có tổng là 10 và hiệu là 4. Đó là hai số nào? Gọi hai số là $x$ và $y$, nên $x + y = 10$ và $x - y = 4$. Cả hai phương trình đều đúng, nên ta có thể cộng các vế trái với nhau và các vế phải với nhau: $(x + y) + (x - y) = 10 + 4$. Các hạng tử $y$ và $-y$ triệt tiêu nhau, và ta được $2x = 14$. @fig:elm-opening cho thấy phép cộng này.

::: figure fig:elm-opening {fig=s14-elm-opening width=0.5}
Cộng hai phương trình $x + y = 10$ và $x - y = 4$. Các hạng tử $y$ và $-y$ triệt tiêu nhau, nên tổng là $2x = 14$, một phương trình chỉ chứa $x$.
:::

Vậy $x = 7$, và khi đó $7 + y = 10$ cho $y = 3$. Thử lại: $7 + 3 = 10$ và $7 - 3 = 4$. Hai số là 7 và 3.

Trong Chương 7, ta đã loại một ẩn bằng phép thế. Trong chương này, ta loại nó bằng cách cộng hoặc trừ cả hai phương trình với nhau. Đó là phương pháp cộng đại số. Nó thường là cách làm ngắn hơn khi không có hệ số nào là 1, và nó dẫn tới một công thức cho nghiệm của mọi hệ hai phương trình bậc nhất.

::: note {for=teachers}
Chương này chứng minh rằng cộng một bội của một phương trình vào phương trình kia không làm thay đổi các nghiệm của hệ, và dựa vào đó để định nghĩa phương pháp cộng đại số. Mục thứ hai nhân các phương trình trước, để một ẩn có các hệ số đối nhau hoặc bằng nhau. Mục thứ ba chứng minh công thức nghiệm khi $ae - bd \neq 0$, và cho thấy các phương trình $0 = 5$ và $0 = 0$ trong các trường hợp còn lại. Mục cuối so sánh hai phương pháp và giải các câu chuyện, trong đó có một chiếc thuyền trên sông. Các lỗi hay gặp là sai dấu khi trừ một phương trình, chỉ nhân một vế, và không thử lại cặp số trong các phương trình ban đầu.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- giải một hệ hai phương trình bậc nhất bằng cách cộng hoặc trừ các phương trình;
- giải thích vì sao cộng một bội của một phương trình vào phương trình kia giữ nguyên các nghiệm;
- nhân một hoặc cả hai phương trình với những số thích hợp trước khi cộng hoặc trừ;
- nhận ra từ $0 = 5$ hay $0 = 0$ rằng một hệ vô nghiệm hay có vô số nghiệm;
- dùng công thức nghiệm của một hệ khi $ae - bd \neq 0$;
- chọn giữa phương pháp thế và phương pháp cộng đại số, và giải các câu chuyện bằng phương pháp cộng đại số.

## Trước khi bắt đầu

Từ Chương 6, bạn cần [[system-of-equations|hệ phương trình]] và [[solution-of-system|nghiệm của hệ]], cùng với sự kiện rằng nhân một phương trình với một số khác 0 giữ nguyên các nghiệm. Từ Chương 7, bạn cần [[substitution-method|phương pháp thế]], để so sánh nó với phương pháp mới. Từ S11, bạn cần [[equivalent-equations|phương trình tương đương]] và cách [[expand|khai triển]] dấu ngoặc với số âm.
