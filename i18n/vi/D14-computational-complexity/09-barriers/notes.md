---
title: "Ghi chú"
source: content/D14-computational-complexity/09-barriers/notes.md
source_hash: "398e12c1"
translator: agent
reviewed_by: ""
---

## Lịch sử

T. Baker, J. Gill và R. Solovay công bố hai lời sấm cho $\mathrm{P}$ và $\mathrm{NP}$ vào năm 1975 [@baker1975]. Năm 1976, J. Hartmanis và J. E. Hopcroft chỉ ra rằng một số dạng tương đối hóa của $\mathrm{P} = \mathrm{NP}$ không thể được trả lời trong lý thuyết tập hợp hình thức hóa [@hartmanis1976].

C. H. Bennett và Gill nghiên cứu lời sấm ngẫu nhiên vào năm 1981 [@bennettgill1981]. Hai ông chứng minh rằng với một $A$ ngẫu nhiên, mỗi lớp trong các lớp cho không gian lôgarit, $\mathrm{P}^A$, $\mathrm{NP}^A$, $\mathrm{PP}^A$ và $\mathrm{PSPACE}^A$ được chứa thực sự trong lớp tiếp theo, với xác suất $1$. Hai ông cũng phỏng đoán rằng một phát biểu về các lớp như vậy đúng khi không có lời sấm nếu nó đúng với xác suất $1$ cho một lời sấm ngẫu nhiên. @pit:barr-random-oracle cho thấy vì sao loại phát biểu phải bị hạn chế.

Năm 1998, H. Buhrman, L. Fortnow và T. Thierauf chứng minh rằng một lớp nằm trên $\mathrm{NEXP}$, có các bit ngẫu nhiên, không thuộc $\mathrm{P/poly}$ [@buhrmanfortnowthierauf1998]. Với một lời sấm nào đó điều này sai, nên chứng minh không tương đối hóa được. Aaronson và Wigderson chỉ ra rằng định lý này đại số hóa được [@aaronsonwigderson2009]. Hai ông đưa ra thuật ngữ “algebrization” (đại số hóa lời sấm) và phần lớn nội dung của @sec:barr-algebrization. Bài báo của hai ông cũng giải thích, với một nhận xét của A. Juma, V. Kabanets, C. Rackoff và A. Shpilka, vì sao tập $L_A$ trong chứng minh Phần 1 của @thm:barr-algebrization trở nên dễ với một mở rộng đa tuyến tính.

## Đi tiếp từ đây

Chương 10 chứng minh một định lý không đúng với mọi lời sấm và đại số hóa được. Cuốn sách về mạch và chứng minh (D24) chứng minh các cận dưới cho các mạch yếu, và nó dùng các mục từ @sec:barr-natural đến @sec:barr-ways-around.

## Sách khác

[@arora2009, Chương 3] viết về phép chéo hóa và các lời sấm. [@arora2009, Chương 23] trình bày các chứng minh tự nhiên.
