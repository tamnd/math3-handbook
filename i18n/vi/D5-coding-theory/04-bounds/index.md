---
title: "Các cận: Singleton, Hamming, Plotkin và Gilbert-Varshamov"
source: content/D5-coding-theory/04-bounds/index.md
source_hash: "54422a7c"
translator: agent
reviewed_by: ""
---

Có thể chọn bao nhiêu từ nhị phân độ dài 8 sao cho hai từ bất kỳ khác nhau ở ít nhất 3 vị trí? Câu trả lời là 20, và với độ dài 9 là 40 (@fig:cbd-opening). Với các từ dài hơn, phần lớn các giá trị chính xác vẫn chưa được biết. Chương này chứng minh các cận từ cả hai phía. Một lập luận đếm cho thấy một mã không thể quá lớn, còn một cách chọn tham lam hoặc ngẫu nhiên cho thấy có những mã lớn.

::: figure fig:cbd-opening {fig=d5-cbd-opening width=1}
Số lớn nhất các từ nhị phân độ dài $n$ mà mọi khoảng cách đều ít nhất là $d$. Các cận của chương này cùng với vài phép tìm kiếm ngắn chứng minh mọi giá trị, trừ ba giá trị được đóng khung. Với các giá trị này, ta lấy $A_2(8, 3) \le 20$ từ các tài liệu.
:::

Với các mã dài, các cận trở thành những đường cong trong mặt phẳng của khoảng cách tương đối $\delta$ và tốc độ $R$. Giữa các đường cong còn một khoảng trống, và với các mã nhị phân chưa ai lấp được nó.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh các cận Singleton, Hamming và Plotkin, và nói cận nào tốt nhất với $n$ và $d$ cho trước;
- nhận ra một mã MDS từ các cột của ma trận sinh hoặc ma trận kiểm tra của nó;
- chứng minh cận Gilbert-Varshamov bằng một cách chọn tham lam, bằng các cột của một ma trận kiểm tra, và bằng một mã tuyến tính ngẫu nhiên;
- biến mỗi cận thành một đường cong cho các mã dài, với miền chính xác của $\delta$;
- quyết định xem một họ mã có tốt tiệm cận hay không.

## Kiến thức cần có

Từ Chương 1, bạn cần khoảng cách tối thiểu (@def:chan-min-distance), tốc độ (@def:chan-rate), các quả cầu và thể tích của chúng (@thm:chan-ball-volume), và @thm:chan-correct-detect. Với các mã dài, bạn cũng cần hàm entropy $h_q$ (@prop:chan-entropy-increasing) và ước lượng thể tích một quả cầu bằng entropy (@thm:chan-ball-entropy). Từ Chương 2, bạn cần ma trận sinh và ma trận kiểm tra, cùng các tập thông tin (@def:lcod-information-set). Bạn cũng cần quy tắc tính khoảng cách tối thiểu theo các cột (@thm:lcod-columns), mã đối ngẫu (@def:lcod-dual) và các mã ngẫu nhiên (@prop:lcod-random-contains).

Một số ví dụ dùng các mã Hamming, các mã đối ngẫu của chúng là các mã đơn hình, và mã Golay của Chương 3. Bạn có thể bỏ qua các ví dụ này. Từ D1, bạn cần bất đẳng thức Markov (@prop:dp-markov) và [[double-counting|đếm bằng hai cách]].
