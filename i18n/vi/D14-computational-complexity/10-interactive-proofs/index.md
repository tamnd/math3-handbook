---
title: "Chứng minh tương tác và IP = PSPACE"
source: content/D14-computational-complexity/10-interactive-proofs/index.md
source_hash: "895c836e"
translator: agent
reviewed_by: ""
---

Một người lạ nói với bạn rằng hai mạng có $1000$ nút có hình dạng khác nhau: không có cách đổi tên nào biến mạng này thành mạng kia. Một danh sách chỉ ra điều đó với từng cách đổi tên sẽ có $1000!$ mục. Thay vào đó, bạn muốn đặt câu hỏi, và muốn được thuyết phục ngay cả khi người lạ có thể nói dối. @fig:ipsp-graphs cho thấy hai mạng nhỏ và một mạng thứ ba mà bạn có thể dùng để đặt câu hỏi.

::: figure fig:ipsp-graphs {fig=d14-ipsp-graphs width=1}
Hai đồ thị có bốn đỉnh, và một bản sao của một trong hai đồ thị đó với các tên mới.
:::

Một chứng chỉ cho một tập trong $\mathrm{NP}$ là một chứng minh được viết ra một lần. Chương này cho phép người đọc chứng minh tung đồng xu và hỏi lại. Nếu các đồng xu được giữ bí mật, hai thông điệp ngắn cho thấy hai đồ thị là khác nhau. Nếu các đồng xu là công khai, một số lượng thông điệp không đổi đưa ta lên không cao hơn $\mathrm{NP}$ bao nhiêu. Nhưng khi số thông điệp là đa thức, đồng xu và câu hỏi đạt tới mỗi tập trong $\mathrm{PSPACE}$.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa một giao thức cùng với tính đầy đủ và tính đúng đắn của giao thức đó, và tính giá trị của bên chứng minh tốt nhất;
- chứng minh cho một bộ kiểm chứng rằng hai đồ thị không đẳng cấu;
- đổi thứ tự các thông điệp trong những giao thức với đồng xu công khai;
- chỉ ra bằng một ánh xạ tuyến tính ngẫu nhiên rằng một tập là lớn;
- biến một công thức thành một đa thức và kiểm tra một tổng gồm $2^n$ giá trị bằng $n$ thông điệp ngắn;
- chứng minh $\mathrm{IP} = \mathrm{PSPACE}$, và nói được chứng minh này thay đổi thế nào khi có một lời sấm.

## Kiến thức cần có

Bạn cần các công thức có lượng từ và $\mathrm{PSPACE}$ (@sec:spcx-tqbf), hệ phân cấp đa thức cùng với các lời sấm của nó (@sec:phie-levels), các lớp có đồng xu (@sec:bppr-classes), các mạch nhỏ (@sec:ckts-classes), và từ Chương 7 bạn cần lớp $\mathrm{\#P}$ (@sec:shrp-class) và các phương trình ngẫu nhiên (@sec:shrp-unique). Từ P1 và P3 bạn cần các biến cố độc lập, kỳ vọng và bất đẳng thức Hoeffding.
