---
title: "Tính toán lượng tử và BQP"
source: content/D14-computational-complexity/08-quantum/index.md
source_hash: "6993eee9"
translator: agent
reviewed_by: ""
---

Tung một đồng xu cân đối hai lần. Lần tung thứ hai không xóa được lần tung thứ nhất: mặt sấp và mặt ngửa lại có khả năng như nhau. Một máy lượng tử có một cổng cũng làm cho $0$ và $1$ có khả năng như nhau nếu ta nhìn sau một bước. Nhưng nếu ta áp dụng cổng đó hai lần và chỉ nhìn ở cuối, ta luôn thấy số $0$ mà ta đã bắt đầu (@fig:bqpc-paths). Làm thế nào mà lần tung đồng xu thứ hai lại xóa được tính ngẫu nhiên của lần thứ nhất?

::: figure fig:bqpc-paths {fig=d14-bqpc-paths width=1}
Hai bước từ $0$. Bên trái, một đồng xu cân đối được tung hai lần, và mỗi đường đi có xác suất $\frac14$. Bên phải là đồng xu lượng tử: số ghi ở một đường đi là biên độ của đường đi đó. Hai đường đi tới $1$ triệt tiêu nhau.
:::

Câu trả lời là: máy này cộng các số có dấu dọc theo các đường đi của nó, và chỉ bình phương ở cuối. Trong chương này ta định nghĩa các mạch hoạt động theo cách đó, và lớp $\mathrm{BQP}$ gồm các bài toán mà các mạch này giải được trong thời gian đa thức. Ta chứng minh một cận trên cho $\mathrm{BQP}$ bằng cách đếm các đường đi. Với các lời sấm, ta chỉ ra các dấu làm được gì và không làm được gì.

## Mục tiêu

Sau chương này bạn có thể:

- tính toán với các trạng thái của nhiều qubit, và tìm các xác suất của một phép đo;
- biến một mạch Boole thành một mạch gồm các cổng Toffoli không để lại rác;
- nói chính xác khi nào một tập thuộc $\mathrm{BQP}$, và chứng minh $\mathrm{BPP} \subseteq \mathrm{BQP} \subseteq \mathrm{PP}$;
- tìm một từ ẩn bằng thuật toán Simon, và chỉ ra rằng các máy có đồng xu cần số câu hỏi lớn theo hàm mũ;
- chứng minh rằng một phép tìm kiếm lượng tử trong $N$ vị trí cần ít nhất $\frac{1}{12} \sqrt{N}$ câu hỏi;
- dựng các lời sấm tách $\mathrm{BQP}$ khỏi $\mathrm{BPP}$ và khỏi $\mathrm{NP}$.

## Kiến thức cần có

Bạn cần các lớp $\mathrm{BPP}$ và $\mathrm{PP}$ (@sec:bppr-classes), phép bỏ phiếu theo đa số (@sec:bppr-amplify), các máy có lời sấm (@sec:phie-oracles) và lớp $\mathrm{\#P}$ (@sec:shrp-class). Từ A1 bạn cần các ma trận trực giao (@def:orthogonal-matrix). Bạn không cần biết vật lý.
