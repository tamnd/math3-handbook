---
title: Thay bóng đèn
source: content/P4-stochastic-processes/07-renewal-theory/01-renw-opening.md
source_hash: "2027d27b"
translator: agent
reviewed_by: ""
---

Một chiếc đèn sáng cả ngày lẫn đêm. Khi bóng đèn của nó hỏng, một bóng mới được lắp vào ngay. Tuổi thọ của các bóng đèn độc lập và có cùng một phân phối, với trung bình 2 nghìn giờ. Trong mười năm, tức là $87.6$ nghìn giờ, chiếc đèn cần bao nhiêu bóng? Và nếu bạn nhìn vào chiếc đèn vào một ngày nào đó, thì bóng đèn đang sáng ở đó đã bao nhiêu tuổi, và nó còn sáng được bao lâu nữa?

Ta đo thời gian bằng nghìn giờ, và cho tuổi thọ có [[gamma-distribution|phân phối gamma]] với tham số hình dạng $2$ và cường độ $1$ (P1, @def:gamma-law). Hàm mật độ của nó là $x e^{-x}$ và trung bình của nó là $2$. @fig:renw-opening cho thấy một chiếc đèn mô phỏng. Một chương trình chạy 200000 chiếc đèn như vậy trong mười năm, từ hạt giống 1, rồi lấy trung bình:

| tại thời điểm $87.6$ | trung bình trên các đèn |
| --- | --- |
| số lần hỏng | $43.56$ |
| tuổi của bóng đang sáng | $1.494$ |
| thời gian đến khi nó hỏng | $1.501$ |

Số thứ nhất gần $87.6 / 2 = 43.8$, nhưng không bằng nó. Hai số còn lại trông như sai. Toàn bộ đời sống của bóng đèn mà ta gặp có trung bình khoảng $3$, trong khi các bóng đèn có tuổi thọ trung bình $2$.

Một đời sống dài phủ nhiều phần của trục thời gian hơn một đời sống ngắn, nên một lần nhìn tại một thời điểm cố định gặp một đời sống dài thường xuyên hơn. P3 đã gặp nghịch lý kiểm tra này cho quá trình Poisson (P3, @prop:mkv-inspection), khi tuổi thọ có phân phối mũ. Chương này tìm các con số cho mọi phân phối của tuổi thọ.

## Động đất như các lần đổi mới

Mọi sự kiện lặp lại với các khoảng cách độc lập cùng phân phối đều dẫn tới cùng một thứ toán học. Các lần quay lại một trạng thái của một xích Markov là những sự kiện như vậy (@prop:cmc-excursions-iid).

Danh mục của USGS có 457 trận động đất với độ lớn từ 7 trở lên trên thế giới từ 1990 đến 2019 [@usgs2026]. Trung bình của 456 khoảng cách là $23.79$ ngày. Nếu các khoảng cách có phân phối mũ thì độ lệch chuẩn của chúng sẽ bằng trung bình, nhưng nó là $25.73$ ngày. Ngoài ra có $36$ khoảng cách ngắn hơn một ngày, trong khi phân phối mũ với trung bình này chỉ kỳ vọng $18.8$. Vậy một quá trình Poisson không phải là một mô hình chính xác cho các thời điểm này: một số trận động đất mạnh đến thành cặp, sát nhau.

Một quá trình với các khoảng cách độc lập cùng phân phối, có phân phối tổng quát, là một mô hình rộng hơn. Nếu các khoảng cách không có phân phối mũ thì thời gian kể từ sự kiện gần nhất có ảnh hưởng đến tương lai.

P3 đã chứng minh rằng số sự kiện đến thời điểm $t$, chia cho $t$, tiến tới $1/\mu$ khi các khoảng cách có trung bình $\mu$ (P3, @prop:slaw-renewal). Bây giờ ta hỏi về trung bình của số này, và về tuổi cùng thời gian đến sự kiện kế tiếp. Ta cũng hỏi về chi phí trên một đơn vị thời gian, nếu mỗi khoảng cách có một chi phí.

::: check chk:renw-opening
1. Một chuyến xe buýt đến đúng 10 phút một lần. Bạn đến vào một thời điểm có phân phối đều. Trung bình của khoảng cách mà bạn rơi vào là bao nhiêu, và thời gian chờ trung bình của bạn là bao nhiêu?
2. Một tuyến thứ hai có các khoảng cách lần lượt là 5 và 15 phút, xen kẽ nhau. Bạn đến vào một thời điểm có phân phối đều trong một chu kỳ 20 phút. Hãy tìm khoảng cách trung bình mà bạn rơi vào và thời gian chờ trung bình của bạn.
3. Bảng cho trung bình $43.56$ lần hỏng. Hãy nhân số này với tuổi thọ trung bình. Vì sao kết quả nhỏ hơn $87.6$?
:::
