import system_info
import process_manager
import file_manager
import resource_monitor
import task_scheduler
import logger
import utils


def main():
    while True:
        print("\n=== OS Manager ===")
        print("1. Информация о системе")
        print("2. Менеджер процессов")
        print("3. Файловый менеджер")
        print("4. Монитор ресурсов")
        print("5. Планировщик задач")
        print("6. Логирование")
        print("7. Утилиты")
        print("0. Выход")

        choice = input("Выбор: ")

        if choice == "1":
            system_info.run()
        elif choice == "2":
            process_manager.run()
        elif choice == "3":
            file_manager.run()
        elif choice == "4":
            resource_monitor.run()
        elif choice == "5":
            task_scheduler.run()
        elif choice == "6":
            logger.run()
        elif choice == "7":
            utils.run()
        elif choice == "0":
            break
        else:
            print("Ошибка")


main()