---
title: "Ghi chú"
source: content/N12-spectral-theory/08-essential-spectrum/notes.md
source_hash: "d75a4827"
translator: agent
reviewed_by: ""
---

## Lịch sử

Weyl [@weyl1909] chứng minh rằng các điểm giới hạn của phổ của một dạng toàn phương bị chặn, cùng với các trị riêng có bội vô hạn của nó, không thay đổi khi thêm vào một dạng hoàn toàn liên tục. Trong cùng bài báo, ông chứng minh rằng mọi toán tử tự liên hợp bị chặn trở thành toán tử đường chéo sau một nhiễu loạn compact (@exr:essp-weyl-form). Tiêu chuẩn dùng các dãy của @thm:essp-weyl-criterion mang tên ông. Floquet [@floquet1883] nghiên cứu các phương trình vi phân tuyến tính với hệ số tuần hoàn và đơn đạo của chúng, và Bloch áp dụng ý tưởng này cho các electron trong tinh thể năm 1928. Kronig và Penney [@kronigpenney1931] giải chính xác một mô hình tuần hoàn gồm các rào thế và tìm ra các dải của @eq:essp-kronig-penney trong giới hạn các rào mỏng (@exr:essp-kronig-wells). Zhislin, van Winter và Hunziker xác định vị trí của phổ cốt yếu của các nguyên tử có nhiều electron trong khoảng từ năm 1960 đến năm 1966. Simon [@simon1983] chứng minh rằng $x^2 y^2$ cho giải thức compact mặc dù nó không dần tới vô cực.

## Đi tiếp từ đây

Chương 9 đếm các trị riêng nhỏ hơn $\inf \sigma_{ess}$ bằng nguyên lý min-max, và Chương 10 tìm các trị riêng của hiđrô mà @thm:essp-schrodinger cho phép ở dưới $0$. Chương 12 nghiên cứu phổ liên tục trên $[0, \infty)$ bằng các toán tử sóng. Quyển C14 dùng định lý của Hunziker, van Winter và Zhislin cho các nguyên tử, và N47 nghiên cứu toán tử hầu Mathieu, có phổ có thể là một tập Cantor, và các thế ngẫu nhiên. Lý thuyết Fredholm của @sec:essp-fredholm có trong N7, Chương 9.

## Sách khác

[@reedsimon1978, Sections XIII.4 and XIII.16] chứng minh định lý Weyl, định lý của Hunziker, van Winter và Zhislin, và cấu trúc dải của các toán tử Schrödinger tuần hoàn. [@teschl2014, Chapter 6] trình bày phổ cốt yếu và các nhiễu loạn compact tương đối cho các toán tử Schrödinger. [@hislopsigal1996, Chapters 7 and 14] đưa ra tiêu chuẩn Weyl và định lý Weyl với nhiều ví dụ. [@kuchment2016] là bài tổng quan về các toán tử tuần hoàn, lý thuyết Floquet-Bloch và cấu trúc của các dải.

Mathlib có các toán tử compact, `IsCompactOperator`, với `IsCompactOperator.add`, `IsCompactOperator.comp_clm` và `IsCompactOperator.clm_comp` cho tổng và tích với các toán tử bị chặn. Nó không có phổ cốt yếu, không có dãy Weyl và không có toán tử tự liên hợp không bị chặn với độ đo phổ [@mathlib2026]. @exr:essp-lean-compact chứng minh rằng có hiệu compact là một quan hệ bắc cầu.
