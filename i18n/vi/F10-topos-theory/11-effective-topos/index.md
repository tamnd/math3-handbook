---
title: "Tính hiện thực hóa được và topos hữu hiệu"
source: content/F10-topos-theory/11-effective-topos/index.md
source_hash: "4dbfe1bc"
translator: agent
reviewed_by: ""
---

Một chứng minh của câu “với mỗi $n$ có $m$ sao cho $n = 2m$ hoặc $n = 2m + 1$” cho nhiều hơn một giá trị chân lý. Nó cho một chương trình nhận $n$ và trả về $m$ cùng trường hợp đúng. Tính hiện thực hóa được lấy điều này làm nghĩa của sự đúng: một phát biểu là đúng khi có một chương trình trả lời nó, và cùng một chương trình phải trả lời cho mọi giá trị của các biến. Chương này dựng một topos trong đó “đúng” có chính xác nghĩa này. Logic của topos đó là logic trực giác, các ánh xạ từ các số đến các số của nó là các hàm mà một chương trình tính được, và các bó đối với phủ định kép của nó là các tập hợp thông thường. @fig:eftp-opening cho thấy các câu trả lời của chương trình cho tám số đầu tiên.

::: figure fig:eftp-opening {fig=f10-eftp-opening width=0.92}
Câu $\forall n \, \exists m \, (n = 2m \vee n = 2m + 1)$ và các câu trả lời của một chương trình hiện thực hóa câu đó. Với mỗi $n$, chương trình trả về một nhân chứng $m$ và một nhãn: $\mathsf{tt}$ cho trường hợp thứ nhất và $\mathsf{ff}$ cho trường hợp thứ hai. Chương trình vẽ hình tính các câu trả lời bằng phép đệ quy của Mục 11.9 và kiểm tra từng đẳng thức.
:::

Mục 11.1 giải thích ý tưởng. Mục 11.2 định nghĩa các đại số tổ hợp tử bộ phận, tức là các đại số của các chương trình, và viết các cặp, các trường hợp, các số và phép đệ quy trong chúng. Mục 11.3 cho hai đại số: mô hình đồ thị và đại số thứ nhất của Kleene. Mục 11.4 nghiên cứu các assembly, tức là các tập có các phần tử hiện thực hóa. Mục 11.5 dựng tripos hiện thực hóa, logic của các vị từ có các phần tử hiện thực hóa. Mục 11.6 và Mục 11.7 dựng topos hiện thực hóa, chứng minh rằng nó là một topos, và chứng minh rằng nó chứa các assembly. Mục 11.8 tìm các tập hợp bên trong topos này và chứng minh rằng nó không phải là một topos Grothendieck. Mục 11.9 tính các số, các hàm và số học của nó.

## Mục tiêu

Sau chương này bạn có thể:

- tính toán trong một đại số tổ hợp tử bộ phận bằng phép trừu tượng hóa, các cặp, các trường hợp, các hạng thức số và phép đệ quy;
- tính phép áp dụng trong mô hình đồ thị, và kiểm tra các tiên đề của $\mathsf{k}$ và $\mathsf{s}$ ở đó;
- chứng minh các phát biểu dạng $\phi \vdash \psi$ trong tripos hiện thực hóa bằng cách đưa ra các phần tử hiện thực hóa;
- tính các giới hạn hữu hạn, các vật con và các vật tập lũy thừa trong một topos hiện thực hóa;
- nhận ra các assembly và các bó đối với phủ định kép bên trong một topos hiện thực hóa;
- tìm các phần tử hiện thực hóa của một câu số học, và chỉ ra rằng một câu không có phần tử hiện thực hóa nào.

## Kiến thức cần có

Từ Chương 4 bạn cần các quan hệ tương đương, các cặp hạt nhân và các tổng của các bó (@def:gira-equivalence-relation, @prop:gira-sums). Từ Chương 3 bạn cần định nghĩa của một topos Grothendieck (@def:shfs-grothendieck-topos). Từ Chương 5 bạn cần định nghĩa của một topos, các ảnh, các vật lũy thừa và các vật số tự nhiên (@def:etop-topos, @thm:etop-image, @thm:etop-ccc, @def:etop-nno). Từ Chương 6 bạn cần phép diễn giải các công thức, các quy tắc suy diễn và định lý Diaconescu (@def:intl-interpretation, @def:intl-deduction, @def:intl-choice, @thm:intl-diaconescu). Từ Chương 8 bạn cần các bó và các vật tách đối với một tôpô, và tôpô phủ định kép (@def:lawt-sheaf, @prop:lawt-separated, @def:lawt-double-negation, @thm:lawt-associated-sheaf). Từ F6 bạn cần các phép liên hợp (@thm:adj-unique, @thm:adj-preserves-limits). Phần 1 của @thm:eftp-functions và một số bài tập dùng lý thuyết tính được; không chứng minh nào khác dùng lý thuyết này.
