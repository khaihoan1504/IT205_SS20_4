import logging

logging.basicConfig(
    filename='roster_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s'
)

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]


def get_str_inp(label):
    while True:
        value = input(label).strip()
        if not value:
            print('Không được để trống!')
            continue
        return value


def find_player_by_id(player_id, roster_list):
    for index, player in enumerate(roster_list):
        if player["player_id"] == player_id:
            return index
    return False


def calculate_actual_pay(player):
    salary = player["salary"]

    if player["status"] == "Benched":
        return salary * 0.5

    return salary


def display_roster(roster_list):
    logging.info('Coach viewed the team roster.')

    if len(roster_list) == 0:
        print('Đội hình hiện đang trống.')
        return

    print('--- ĐỘI HÌNH RIKKEI ESPORTS ---')
    print(f'{"ID":<8} | {"Tên tuyển thủ":<20} | {"Vị trí":<15} | {"Lương":<12} | Trạng thái')
    print('-' * 80)

    for player in roster_list:
        status = player.get("status", "Unknown")

        name = player["name"]

        if status == "Benched":
            name += ' [DỰ BỊ]'

        print(
            f'{player["player_id"]:<8} | '
            f'{name:<20} | '
            f'{player["role"]:<15} | '
            f'{player["salary"]:<12,.1f} | '
            f'{status}'
        )


def sign_player(roster_list):
    print('--- CHIÊU MỘ TUYỂN THỦ MỚI ---')

    player_id = get_str_inp('Nhập mã tuyển thủ: ').strip().upper()

    if find_player_by_id(player_id, roster_list) is not False:
        print(f'Lỗi: Mã tuyển thủ {player_id} đã tồn tại.')
        logging.warning(
            f'Failed to sign player - Duplicate player ID {player_id}'
        )
        return

    name = get_str_inp('Nhập tên tuyển thủ: ').title()
    role = get_str_inp('Nhập vị trí thi đấu: ').title()

    while True:
        try:
            salary = float(input('Nhập mức lương hàng tháng: '))

            if salary <= 0:
                print('Lương phải là số dương. Vui lòng nhập lại.')
                continue

            break

        except ValueError:
            print('Lương phải là số. Vui lòng nhập lại.')
            logging.warning(
                'Failed to sign player - Invalid salary input'
            )

    roster_list.append(
        {
            "player_id": player_id,
            "name": name,
            "role": role,
            "salary": salary,
            "status": "Active"
        }
    )

    print(f'Thành công: Đã chiêu mộ tuyển thủ {name}.')
    logging.info(
        f'Signed new player {name} with salary {salary}'
    )


def update_player_status(roster_list):
    print('--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---')

    player_id = get_str_inp(
        'Nhập mã tuyển thủ cần cập nhật: '
    ).strip().upper()

    index = find_player_by_id(player_id, roster_list)

    if index is False:
        print(f'Không tìm thấy tuyển thủ mang mã {player_id}.')
        logging.warning(
            f'Failed to update player - Player ID {player_id} not found'
        )
        return

    player = roster_list[index]

    print()
    print('Tuyển thủ:', player["name"])
    print('Vị trí:', player["role"])
    print('Lương hiện tại:', f'{player["salary"]:,.1f}')
    print('Trạng thái hiện tại:', player["status"])
    print()

    print('1. Cập nhật lương')
    print('2. Cập nhật trạng thái')

    choice = get_str_inp(
        'Chọn chức năng cập nhật (1-2): '
    )

    if choice == '1':

        while True:
            try:
                new_salary = float(
                    input('Nhập mức lương mới: ')
                )

                if new_salary <= 0:
                    print('Lương phải là số dương.')
                    continue

                old_salary = player["salary"]
                player["salary"] = new_salary

                print(
                    f'Thành công: Đã cập nhật lương cho tuyển thủ {player_id}.'
                )

                logging.info(
                    f'Updated player {player_id} salary from {old_salary} to {new_salary}'
                )

                break

            except ValueError:
                print('Lương phải là số.')

    elif choice == '2':

        print('1. Active')
        print('2. Benched')

        status_choice = get_str_inp(
            'Nhập lựa chọn trạng thái (1-2): '
        )

        old_status = player["status"]

        if status_choice == '1':
            player["status"] = 'Active'

        elif status_choice == '2':
            player["status"] = 'Benched'

        else:
            print('Sai lựa chọn!')
            return

        print(
            f'Thành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.'
        )

        logging.info(
            f'Updated player {player_id} status from {old_status} to {player["status"]}'
        )


def generate_payroll_report(roster_list):
    print('--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---')

    if len(roster_list) == 0:
        print('Đội hình hiện đang trống. Tổng quỹ lương: 0.0')
        return

    total = 0

    print(
        f'{"ID":<8} | {"Tên tuyển thủ":<15} | {"Trạng thái":<10} | {"Lương gốc":<12} | Lương thực nhận'
    )

    print('-' * 80)

    try:
        for player in roster_list:
            actual_pay = calculate_actual_pay(player)

            print(
                f'{player["player_id"]:<8} | '
                f'{player["name"]:<15} | '
                f'{player["status"]:<10} | '
                f'{player["salary"]:<12,.1f} | '
                f'{actual_pay:,.1f}'
            )

            total += actual_pay

    except KeyError as e:
        print('Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.')
        logging.error(
            f'Missing key while generating payroll report: {e}'
        )
        total = 0

    print('-' * 80)
    print(f'Tổng quỹ lương hàng tháng: {total:,.1f}')

    logging.info(
        f'Generated monthly payroll report. Total: {total}'
    )


while True:
    print('''===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====
1. Xem đội hình thi đấu hiện tại
2. Chiêu mộ tuyển thủ mới
3. Cập nhật lương & Trạng thái thi đấu
4. Báo cáo quỹ lương hàng tháng
5. Thoát hệ thống
==================================================''')

    choice = get_str_inp(
        'Chọn chức năng (1-5): '
    )

    print()

    match choice:
        case '1':
            display_roster(roster)
            print()

        case '2':
            sign_player(roster)
            print()

        case '3':
            update_player_status(roster)
            print()

        case '4':
            generate_payroll_report(roster)
            print()

        case '5':
            logging.info('System shutdown.')
            print('Tạm biệt!')
            break

        case _:
            print('Sai lựa chọn!\n')