---
title: Ghi chú
source: content/N1-calculus/15-power-series/notes.md
source_hash: "9c5a7dcd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Madhava ở Sangamagrama, Kerala, khoảng năm 1400, đã tìm ra các chuỗi của $\sin$, $\cos$ và $\arctan$, và với chuỗi cuối cùng ông đã tính $\pi$ [@oconnor2000m]. Ở châu Âu, James Gregory tìm lại chuỗi arctang, và ông gửi chuỗi Taylor tổng quát cho John Collins trong một lá thư ngày 15 tháng 2 năm 1671, rất lâu trước khi Brook Taylor công bố nó năm 1715 [@oconnor2000g]. Isaac Newton tìm ra chuỗi nhị thức cho số mũ phân số năm 1665, và ông mô tả nó trong các lá thư năm 1676 [@hairer2008, Chapter I].

John Machin tìm ra công thức @eq:ps-machin, và William Jones công bố nó năm 1706 trong cuốn *Synopsis palmariorum matheseos* của ông, cùng với $\pi$ tới hơn 100 chữ số thập phân [@oconnor2003m].

Các câu hỏi của chương này xuất hiện cùng với tính chặt chẽ của thế kỷ 19. Augustin-Louis Cauchy, trong *Cours d'analyse* năm 1821, đã dùng tiêu chuẩn căn để tìm nơi một chuỗi lũy thừa hội tụ [@cauchy1821; @bradley2009]. Công thức @eq:ps-cauchy-hadamard bị lãng quên, và Jacques Hadamard tìm lại nó trong luận án năm 1892 của ông [@hadamard1892]. Niels Henrik Abel chứng minh chuỗi nhị thức cho mọi số mũ thực năm 1826, và trong cùng bài báo đó, chứng minh cả @thm:abel [@abel1826]. Alfred Tauber chứng minh mệnh đề đảo một phần của @exr:ps-tauber năm 1897 [@tauber1897].

## Đi tiếp từ đây

Chương 16 định nghĩa $\exp$, $\sin$ và $\cos$ bằng các chuỗi của @ex:ps-exp-sin-cos, chứng minh các tính chất của chúng bằng @thm:power-series-differentiable và @thm:cauchy-product, định nghĩa $\ln$ và $\arctan$, và chứng minh công thức @eq:ps-machin. Chương 17 giải phương trình vi phân bằng chuỗi lũy thừa, như trong @exr:ps-ode. Câu hỏi mở đầu, vì sao chuỗi cho $1/(1 + x^2)$ dừng lại tại $|x| = 1$, được trả lời trong giải tích phức (N5). Bán kính là khoảng cách từ tâm tới điểm gần nhất mà tại đó hàm số không thể mở rộng được, và $1/(1 + z^2)$ có các cực tại $z = \pm i$, cách 0 một khoảng bằng 1. Hàm phẳng của @ex:ps-flat không có mở rộng giải tích lên số phức.

## Sách khác

[@abbott2015, Sections 6.5 and 6.6] trình bày chuỗi lũy thừa và chuỗi Taylor cùng với hội tụ đều, và chứng minh định lý Abel. [@rudin1976, Chapters 3 and 8] đưa ra tiêu chuẩn căn với giới hạn trên và xây dựng hàm mũ từ chuỗi của nó. [@spivak2008] có các chương về hội tụ đều và chuỗi lũy thừa. [@knopp1990] trình bày chuỗi kép và các phương pháp lấy tổng mà định lý Abel mở đầu. [@hairer2008, Chapter I] cho thấy Newton và Euler đã tính toán với chuỗi như thế nào.
