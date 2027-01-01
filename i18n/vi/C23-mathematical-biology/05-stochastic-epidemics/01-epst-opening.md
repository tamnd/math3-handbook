---
title: Cùng một dịch bệnh mười nghìn lần
source: content/C23-mathematical-biology/05-stochastic-epidemics/01-epst-opening.md
source_hash: "c490cf3e"
translator: agent
reviewed_by: ""
---

Một người đang nhiễm đến một thị trấn có 1 000 người, và trong thị trấn không ai có miễn dịch. Thị trấn và bệnh lây nhiễm của nó là hư cấu. Như trong @sec:sirm-opening, một người đang nhiễm vẫn đang lây nhiễm trong một thời gian ngẫu nhiên, và [[basic-reproduction-number|số sinh sản cơ bản]] là $R_0 = 2$. Có bao nhiêu người của thị trấn bị nhiễm trước khi dịch bệnh kết thúc? Chương 4 cho một con số. Chương này hỏi phân phối của con số đó.

## Luật chơi

Ta lấy thời gian lây nhiễm trung bình làm đơn vị thời gian. Một người đang lây nhiễm vẫn đang lây nhiễm trong một thời gian có phân phối mũ với trung bình 1. Trong thời gian này người đó gặp mỗi người khác của thị trấn với tốc độ $2/1000$, độc lập với mọi lần gặp khác. Một lần gặp một người dễ nhiễm làm người đó bị nhiễm, và sau đó người này đang lây nhiễm theo cùng cách đó. Một lần gặp một người đang nhiễm hoặc đã hồi phục không có tác dụng gì. Một người đã hồi phục có miễn dịch vĩnh viễn, và không ai vào hoặc rời thị trấn.

Lúc đầu cả 1 000 người đều dễ nhiễm, nên người đầu tiên gặp những người dễ nhiễm với tổng tốc độ $1000 \cdot 2/1000 = 2$, và người đó vẫn đang lây nhiễm trong một thời gian trung bình 1. Vậy trung bình người đó lây cho 2 người, và đây là ý nghĩa của $R_0 = 2$. @sec:epst-sellke phát biểu các luật này thành một định nghĩa.

Một máy tính có thể chơi trò chơi này nhiều lần. Chương trình của @sec:epst-sellke chơi nó $10\,000$ lần, với bộ sinh PCG của thư viện Go, khởi đầu từ hạt giống $(1000, 2)$. Trong mỗi lần chạy, chương trình ghi lại số cuối cùng của những người trong thị trấn đã nhiễm, không tính người đầu tiên.

## Các lần chạy cho thấy điều gì

Các kết quả rơi vào hai nhóm, và không có gì ở giữa hai nhóm.

- Trong $5\,088$ lần chạy, dịch bệnh kết thúc với nhiều nhất 44 người đã nhiễm. Trung bình của các lần chạy này là $1.010$.
- Trong $4\,912$ lần chạy, dịch bệnh kết thúc với từ 656 đến 886 người đã nhiễm. Trung bình của các lần chạy này là $795.9$.
- Không có lần chạy nào kết thúc với một số nằm giữa 45 và 655.

@fig:epst-histogram cho thấy $10\,000$ quy mô cuối cùng trong các ô có độ rộng 20. Ô thứ nhất, từ 0 đến 19, chứa $5\,076$ lần chạy, và hai ô kế tiếp chứa thêm 12 lần chạy. Các lần chạy lớn tạo thành một đỉnh quanh 800.

::: figure fig:epst-histogram {fig=c23-epst-histogram width=0.8}
Các quy mô cuối cùng của $10\,000$ lần chạy của dịch bệnh trong thị trấn hư cấu có 1 000 người, với $R_0 = 2$ và các thời gian lây nhiễm có phân phối mũ, trong các ô có độ rộng 20. Cột ở bên trái chứa $5\,076$ lần chạy. Đường nét đứt nằm tại $1000 z = 797$, trong đó $z$ là nghiệm của $1 - z = e^{-2 z}$.
:::

Chương 4 chỉ thấy đỉnh này. [[sir-model|Mô hình SIR]] của @sec:sirm-final-size với $R_0 = 2$ và một điểm xuất phát nhỏ cho tỉ phần cuối cùng $z$ của những người đã nhiễm là nghiệm trong $(0, 1)$ của [[final-size-equation|phương trình quy mô cuối cùng]] $1 - z = e^{-2 z}$, nên $z = 0.7968$. Điều này cho 797 người, gần với trung bình $795.9$ của các lần chạy lớn. Nhưng phương trình vi phân không có may rủi trong nó. Nó không thể nói rằng trong khoảng một nửa số lần chạy, sự lây nhiễm biến mất ngay lập tức.

## Vì sao một nửa số lần chạy kết thúc sớm

Lúc đầu sự lây nhiễm phụ thuộc vào một vài người, và may rủi quyết định. Người đầu tiên gặp những người dễ nhiễm với tốc độ 2 và hồi phục với tốc độ 1. Sự kiện đến trước trong hai sự kiện này là một lần hồi phục với xác suất $1/(1 + 2) = 1/3$. Vậy với xác suất $1/3$ người đầu tiên không lây cho ai, và dịch bệnh kết thúc với 0 ca bệnh. Ngay cả sau một hoặc hai ca bệnh mới, mọi người đang nhiễm có thể hồi phục trước khi họ truyền bệnh đi.

Khi ít người đang nhiễm, gần như mọi người mà họ gặp đều dễ nhiễm, nên mỗi người đang nhiễm bắt đầu một dịch bệnh nhỏ của riêng mình, độc lập với những người khác. Khi đó số ca bệnh tăng giống như một quá trình phân nhánh của P4, trong đó mỗi người có một số con ngẫu nhiên với trung bình $R_0 = 2$. Một quá trình như vậy tuyệt chủng với một xác suất $q < 1$, và @sec:epst-threshold cho thấy rằng ở đây $q = 1/R_0 = 1/2$. Đây là tỉ phần của các lần chạy nhỏ. Tỉ phần quan sát được $0.5088$ khác $1/2$ một khoảng $1.76$ sai số chuẩn, vì một sai số chuẩn là $\sqrt{0.25/10\,000} = 0.005$.

Nếu sự lây nhiễm sống sót qua các ca bệnh đầu tiên, nó gặp một thị trấn vẫn còn gần như hoàn toàn dễ nhiễm. Khi đó nó tăng cho đến khi số ca bệnh có cỡ bằng cỡ của thị trấn, và luật số lớn bắt đầu chi phối. Khi đó tỉ phần cuối cùng gần với nghiệm $z$ của cùng phương trình như trong Chương 4.

## Các câu hỏi của chương

Các lần chạy đặt ra những câu hỏi mà chương này trả lời.

- Phân phối chính xác của quy mô cuối cùng trong một thị trấn có $n$ người là gì? @sec:epst-sellke cho một cách dựng dịch bệnh trong đó quy mô cuối cùng là một hàm đơn giản của các số độc lập, và @sec:epst-exact-law tính phân phối của nó.
- Vì sao quy mô cuối cùng tách thành hai nhóm khi thị trấn lớn lên, và với các xác suất nào? @sec:epst-threshold chứng minh điều này, và cho thấy rằng xác suất của một đợt bùng phát nhỏ phụ thuộc vào phân phối của thời gian lây nhiễm, còn $z$ thì không.
- Các độ lệch của một đợt bùng phát lớn so với $n z$ lớn đến đâu? @sec:epst-final-size-clt cho một phân phối chuẩn.
- Vì sao phương trình của Chương 4 mô tả một dịch bệnh lớn theo thời gian? @sec:epst-kurtz chứng minh một luật số lớn cho các xích Markov.
- Điều gì xảy ra khi những người đã hồi phục có thể bị nhiễm lại? @sec:epst-sis cho thấy rằng sự lây nhiễm biến mất trong mọi thị trấn, nhưng sau một thời gian tăng theo hàm mũ với cỡ của thị trấn.

::: pitfall pit:epst-mean (Trung bình của mọi lần chạy)
Trung bình của cả $10\,000$ quy mô cuối cùng là $391.5$, và không có lần chạy nào kết thúc gần nó. Một báo cáo chỉ cho trung bình này mô tả một dịch bệnh không bao giờ xảy ra. Hãy cho xác suất của một đợt bùng phát lớn và quy mô trung bình của một đợt bùng phát lớn thành hai con số.
:::

::: check chk:epst-opening
1. Vì sao xác suất để người đầu tiên không lây cho ai bằng $1/3$? Số nào thay cho nó nếu người đầu tiên đang lây nhiễm trong thời gian cố định 1?
2. Tỉ phần quan sát được của các lần chạy nhỏ là $0.5088$. Con số này cách $1/2$ bao nhiêu sai số chuẩn?
3. Trung bình của các lần chạy lớn là $795.9$, và $1000 z = 796.8$. Vì sao bạn chờ đợi hai số này gần nhau, và vì sao chúng không nhất thiết bằng nhau?
:::
